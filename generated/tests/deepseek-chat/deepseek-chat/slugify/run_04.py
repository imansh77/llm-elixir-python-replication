import json
from pathlib import Path
import pytest
from unittest.mock import mock_open, patch

from implementation import slugify


@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }


class TestSlugifyBasic:
    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_empty_string_returns_none(self, mock_json, mock_file):
        assert slugify("") is None
        assert slugify("  ") is None

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_punctuation_only_returns_none(self, mock_json, mock_file):
        assert slugify("!@#$%") is None

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_whitespace_normalization(self, mock_json, mock_file):
        assert slugify("  hello   world  ") == "hello-world"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_lowercase_default(self, mock_json, mock_file):
        assert slugify("Hello World") == "hello-world"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_custom_separator(self, mock_json, mock_file):
        assert slugify("hello world", separator="_") == "hello_world"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_empty_separator(self, mock_json, mock_file):
        assert slugify("hello world", separator="") == "helloworld"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_mixed_case_preservation(self, mock_json, mock_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


class TestSlugifyTruncation:
    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_truncate_longer_than_result(self, mock_json, mock_file):
        assert slugify("hello world", truncate=20) == "hello-world"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_truncate_valid_boundary(self, mock_json, mock_file):
        assert slugify("hello world", truncate=10) == "hello-world"
        assert slugify("hello world", truncate=7) == "hello"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_truncate_too_small(self, mock_json, mock_file):
        assert slugify("hello world", truncate=1) == "h"
        assert slugify("hello world", truncate=0) == ""


class TestSlugifyTransliteration:
    def test_chinese_transliteration(self, mock_transliteration_data):
        with patch("builtins.open", mock_open()) as mock_file, \
             patch("json.load", return_value=mock_transliteration_data):
            assert slugify("你好") == "ni-hao"

    def test_partial_transliteration_with_ignore(self, mock_transliteration_data):
        with patch("builtins.open", mock_open()) as mock_file, \
             patch("json.load", return_value=mock_transliteration_data):
            assert slugify("你好", ignore="你") == "你-hao"

    def test_non_transliterated_chars_remain(self):
        with patch("builtins.open", mock_open()) as mock_file, \
             patch("json.load", return_value={"233": "e"}):
            assert slugify("café") == "cafe"


class TestSlugifyIgnoreCharacters:
    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_ignore_single_char(self, mock_json, mock_file):
        assert slugify("hello-world", ignore="-") == "hello-world"
        assert slugify("hello@world", ignore="@") == "hello@world"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_ignore_list(self, mock_json, mock_file):
        assert slugify("x+y=z", ignore=["+", "="]) == "x+y=z"

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load", return_value={})
    def test_ignore_preserves_case(self, mock_json, mock_file):
        assert slugify("HelloWorld", ignore="W", lowercase=False) == "helloWorld"
        assert slugify("HelloWorld", ignore="W") == "helloworld"