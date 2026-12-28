import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

from implementation import slugify


@pytest.fixture
def mock_translit_data():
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
        assert slugify("Hello   World") == "hello-world"

    def test_leading_trailing_spaces_trimmed(self):
        assert slugify("  Hello World  ") == "hello-world"

    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_lowercase_disabled(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_mixed_case_with_lowercase_disabled(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


class TestSlugifyTruncation:
    def test_truncate_longer_than_slug(self):
        assert slugify("Hello World", truncate=20) == "hello-world"

    def test_truncate_to_first_word(self):
        assert slugify("Hello World", truncate=5) == "hello"

    def test_truncate_between_words(self):
        assert slugify("Hello World", truncate=8) == "hello"

    def test_truncate_too_small_returns_none(self):
        assert slugify("Hello World", truncate=1) is None

    def test_truncate_exact_word_boundary(self):
        assert slugify("Hello World", truncate=5) == "hello"
        assert slugify("Hello World", truncate=11) == "hello-world"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_translit_data
            )
            assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignored_chars(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_translit_data
            )
            assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_normalization(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                mock_translit_data
            )
            assert slugify("é") == "e"

    def test_unicode_without_transliteration_returns_none(self):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
                {}
            )
            assert slugify("你好") is None


class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        assert slugify("Hello-World", ignore="-") == "hello-world"

    def test_ignore_multiple_chars(self):
        assert slugify("Hello$World", ignore=["$", "l"]) == "hello$world"

    def test_ignore_preserves_case(self):
        assert slugify("Hello$World", ignore="$", lowercase=False) == "Hello$World"

    def test_ignore_with_truncation(self):
        assert slugify("Hello$World", ignore="$", truncate=8) == "hello$wo"


class TestSlugifyEdgeCases:
    def test_separator_in_ignore(self):
        assert slugify("Hello-World", separator="-", ignore="-") == "hello-world"

    def test_all_ignored_chars_returns_none(self):
        assert slugify("$$$", ignore="$") is None

    def test_ignored_chars_with_no_valid_chars_returns_none(self):
        assert slugify("$$$Hello", ignore=["$", "H", "e", "l", "o"]) is None

    def test_whitespace_in_ignore(self):
        assert slugify("Hello World", ignore=" ") == "hello world"

    def test_ignore_with_empty_string_returns_none(self):
        assert slugify("", ignore="abc") is None


class TestSlugifyFileHandling:
    def test_missing_translit_file_falls_back_to_empty_map(self):
        with patch("pathlib.Path.exists", return_value=False):
            assert slugify("é") == "e"  # Falls back to NFKC normalization

    def test_invalid_json_file_raises_exception(self):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = "{invalid}"
            with pytest.raises(json.JSONDecodeError):
                slugify("test")