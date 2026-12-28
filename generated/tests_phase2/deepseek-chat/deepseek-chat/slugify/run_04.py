import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

from implementation import slugify


@pytest.fixture
def mock_transliteration_data():
    """Fixture providing mock transliteration data."""
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "12354": "a",
        "12356": "i",
    }


class TestSlugifyBasic:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!@#$%") is None

    def test_basic_ascii_conversion(self):
        assert slugify("Hello World") == "hello-world"

    def test_punctuation_removal(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces_collapsed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_lowercase_disabled(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("hello", truncate=1) is None


class TestSlugifyWithUnicode:
    def test_unicode_transliteration(self, mock_transliteration_data):
        with patch("pathlib.Path.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_transliteration_data
            )
            assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignored_chars(self, mock_transliteration_data):
        with patch("pathlib.Path.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_transliteration_data
            )
            assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_normalization(self, mock_transliteration_data):
        with patch("pathlib.Path.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_transliteration_data
            )
            assert slugify("é") == "e"

    def test_unicode_no_transliteration_fallback(self):
        with patch("pathlib.Path.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = "{}"
            assert slugify("こんにちは") == "konnichiha"


class TestSlugifyEdgeCases:
    def test_ignore_single_char(self):
        assert slugify("a.b.c", ignore=".") == "a.b.c"

    def test_ignore_multiple_chars(self):
        assert slugify("a.b-c", ignore=[".", "-"]) == "a.b-c"

    def test_leading_trailing_separators_removed(self):
        assert slugify("-hello-world-") == "hello-world"

    def test_all_ignored_chars(self):
        assert slugify("...", ignore=".") == "..."

    def test_mixed_ignored_and_non_ignored(self):
        assert slugify("a.b!c", ignore=".") == "a.b-c"

    def test_truncate_preserves_ignored_chars(self):
        assert slugify("a.b.c.d", ignore=".", truncate=5) == "a.b.c"


class TestSlugifyFileHandling:
    def test_missing_transliteration_file(self):
        with patch("pathlib.Path.open", side_effect=FileNotFoundError):
            assert slugify("hello") == "hello"

    def test_invalid_json_file(self):
        with patch("pathlib.Path.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = "{invalid}"
            assert slugify("hello") == "hello"