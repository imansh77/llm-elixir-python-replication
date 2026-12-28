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


@pytest.fixture
def mock_slugify_data_file(mock_transliteration_data):
    data = json.dumps(mock_transliteration_data)
    with patch("builtins.open", mock_open(read_data=data)):
        yield


class TestSlugifyBasic:
    def test_basic_string(self, mock_slugify_data_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self, mock_slugify_data_file):
        assert slugify("") is None

    def test_punctuation_only(self, mock_slugify_data_file):
        assert slugify("!@#$%") is None

    def test_whitespace_only(self, mock_slugify_data_file):
        assert slugify("   ") is None


class TestSlugifyOptions:
    def test_custom_separator(self, mock_slugify_data_file):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator(self, mock_slugify_data_file):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_lowercase_false(self, mock_slugify_data_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self, mock_slugify_data_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_smaller_than_word(self, mock_slugify_data_file):
        assert slugify("Hello", truncate=2) == ""

    def test_truncate_exact_length(self, mock_slugify_data_file):
        assert slugify("Hello World", truncate=10) == "hello"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_slugify_data_file):
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignore(self, mock_slugify_data_file):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_normalization(self, mock_slugify_data_file):
        assert slugify("café") == "cafe"


class TestSlugifyEdgeCases:
    def test_repeated_separators(self, mock_slugify_data_file):
        assert slugify("foo---bar") == "foo-bar"

    def test_leading_trailing_separators(self, mock_slugify_data_file):
        assert slugify("---foo-bar---") == "foo-bar"

    def test_mixed_case_with_lowercase_true(self, mock_slugify_data_file):
        assert slugify("MiXeD CaSe") == "mixed-case"

    def test_ignore_single_char(self, mock_slugify_data_file):
        assert slugify("Hello@World", ignore="@") == "hello@world"

    def test_ignore_multiple_chars(self, mock_slugify_data_file):
        assert slugify("Hello@World#Python", ignore=["@", "#"]) == "hello@world#python"


class TestSlugifyFileHandling:
    def test_missing_data_file(self):
        with patch("pathlib.Path.exists", return_value=False):
            with pytest.raises(FileNotFoundError):
                slugify("test")