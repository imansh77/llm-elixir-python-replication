import pytest
import json
import os
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for creating a mock slugify_data.json
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

@pytest.fixture
def mock_file(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        yield

class TestSlugifyBasic:
    def test_default_behavior(self, mock_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self, mock_file):
        assert slugify("") is None

    def test_punctuation_only(self, mock_file):
        assert slugify("!@#$%") is None

    def test_whitespace_only(self, mock_file):
        assert slugify("   ") is None

    def test_mixed_case(self, mock_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_no_separator(self, mock_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator(self, mock_file):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_leading_trailing_spaces(self, mock_file):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_spaces(self, mock_file):
        assert slugify("foo    bar") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact_length(self, mock_file):
        assert slugify("Call me maybe", truncate=8) == "call-me"

    def test_truncate_mid_word(self, mock_file):
        assert slugify("Hello World", truncate=4) == "hell"

    def test_truncate_small_value(self, mock_file):
        assert slugify("Hello World", truncate=1) == "h"

    def test_truncate_larger_than_slug(self, mock_file):
        assert slugify("Hello", truncate=10) == "hello"

class TestSlugifyIgnore:
    def test_ignore_single_char(self, mock_file):
        assert slugify("你好，世界", ignore=["你"]) == "ni-hao-shi-jie"

    def test_ignore_multiple_chars(self, mock_file):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_non_alphanumeric(self, mock_file):
        assert slugify("Hello!World", ignore=["!"]) == "hello!world"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_file):
        assert slugify("é") == "e"

    def test_chinese_transliteration(self, mock_file):
        assert slugify("你好") == "ni-hao"

    def test_mixed_languages(self, mock_file):
        assert slugify("Hello 你好") == "hello-ni-hao"

class TestSlugifyEdgeCases:
    def test_no_valid_chars_after_transliteration(self, mock_file):
        # Mock data doesn't contain these codepoints, they'll be removed
        assert slugify("¿¡") is None

    def test_truncate_to_zero(self, mock_file):
        assert slugify("Hello", truncate=0) is None

    def test_ignore_all_chars(self, mock_file):
        assert slugify("abc", ignore=["a", "b", "c"]) == "abc"

    def test_separator_in_ignore(self, mock_file):
        assert slugify("a-b", ignore=["-"]) == "a-b"