import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

from implementation import slugify


@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }


@pytest.fixture(autouse=True)
def setup_transliteration_data(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(
            mock_transliteration_data
        )
        yield


class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_simple_ascii(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar") == "foo-bar"


class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        assert slugify("Call me maybe", truncate=8) == "call-me"

    def test_truncate_short(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_short(self):
        assert slugify("Call me maybe", truncate=1) is None

    def test_truncate_longer_than_slug(self):
        assert slugify("short", truncate=10) == "short"


class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_ignore_multiple_chars(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_string(self):
        assert slugify("Hello @World", ignore="@") == "hello-@world"

    def test_ignore_list(self):
        assert slugify("Hello @World", ignore=["@", "H"]) == "Hello-@world"


class TestSlugifyUnicode:
    def test_transliteration(self):
        assert slugify("é你好") == "e-ni-hao"

    def test_non_transliterated_unicode(self):
        assert slugify("こんにちは") == "konnichiha"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"


class TestSlugifyEdgeCases:
    def test_all_ignored_chars(self):
        assert slugify("@@@", ignore="@") == "@@@"

    def test_truncate_after_ignore(self):
        assert slugify("Hello @World", ignore="@", truncate=8) == "hello-@w"

    def test_ignore_not_in_string(self):
        assert slugify("Hello World", ignore="@") == "hello-world"