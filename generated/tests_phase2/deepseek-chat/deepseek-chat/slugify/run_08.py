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
        "19990": "Shi ",
        "30028": "Jie ",
    }


@pytest.fixture
def mock_file(mock_transliteration_data):
    data = json.dumps(mock_transliteration_data)
    return mock_open(read_data=data)


class TestSlugifyBasic:
    def test_default_behavior(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("Hello, World!") == "hello-world"

    def test_empty_string_returns_none(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("") is None

    def test_punctuation_only_returns_none(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("!@#$%") is None

    def test_whitespace_only_returns_none(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("   ") is None


class TestSlugifyOptions:
    def test_custom_separator(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_shorter_than_word(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("Hello World", truncate=3) == ""

    def test_truncate_between_words(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_single_char(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("你好，世界", ignore="你") == "你-shi-jie"

    def test_ignore_multiple_chars(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


class TestSlugifyUnicodeHandling:
    def test_transliteration(self, mock_file, mock_transliteration_data):
        with patch("builtins.open", mock_file):
            # 你 (Ni) 好 (Hao) 世 (Shi) 界 (Jie)
            assert slugify("你好世界") == "ni-hao-shi-jie"

    def test_mixed_language(self, mock_file, mock_transliteration_data):
        with patch("builtins.open", mock_file):
            assert slugify("Hello 你好") == "hello-ni-hao"

    def test_normalization(self, mock_file, mock_transliteration_data):
        with patch("builtins.open", mock_file):
            # é (e) should be normalized from é to e
            assert slugify("café") == "cafe"


class TestSlugifyEdgeCases:
    def test_multiple_spaces(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("  foo   bar  ") == "foo-bar"

    def test_leading_trailing_separators(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("-test-string-") == "test-string"

    def test_consecutive_separators(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("foo---bar") == "foo-bar"

    def test_ignore_characters_in_middle(self, mock_file):
        with patch("builtins.open", mock_file):
            assert slugify("a*b*c", ignore="*") == "a*b*c"


class TestSlugifyErrorCases:
    def test_missing_data_file(self):
        with pytest.raises(FileNotFoundError):
            slugify("test")