import json
import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

# Fixture for mock file handling
@pytest.fixture
def mock_file(mock_transliteration_data):
    mock_data = json.dumps(mock_transliteration_data)
    with patch("builtins.open", mock_open(read_data=mock_data)):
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

    def test_mixed_whitespace(self, mock_file):
        assert slugify("  foo   bar  ") == "foo-bar"

class TestSlugifyOptions:
    def test_custom_separator(self, mock_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self, mock_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self, mock_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self, mock_file):
        assert slugify("Hello", truncate=1) is None

    def test_ignore_chars(self, mock_file):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

class TestSlugifyUnicode:
    def test_transliteration(self, mock_file):
        assert slugify("é") == "e"

    def test_chinese_transliteration(self, mock_file):
        assert slugify("你好") == "ni-hao"

    def test_mixed_languages(self, mock_file):
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_normalization(self, mock_file):
        assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_no_valid_chars_after_transliteration(self, mock_file):
        assert slugify("¿") is None

    def test_truncate_exact_length(self, mock_file):
        assert slugify("one two three", truncate=11) == "one-two"

    def test_ignore_all_chars(self, mock_file):
        assert slugify("abc", ignore=["a", "b", "c"]) == "abc"

    def test_separator_in_ignore(self, mock_file):
        assert slugify("a-b", ignore=["-"]) == "a-b"

    def test_multiple_separators(self, mock_file):
        assert slugify("a  b", separator="_") == "a_b"

class TestSlugifyFileHandling:
    def test_missing_file(self):
        with patch("builtins.open", side_effect=FileNotFoundError):
            with pytest.raises(FileNotFoundError):
                slugify("test")

    def test_invalid_json(self):
        with patch("builtins.open", mock_open(read_data="invalid")):
            with pytest.raises(json.JSONDecodeError):
                slugify("test")