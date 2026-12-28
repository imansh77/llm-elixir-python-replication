import json
from pathlib import Path
import pytest
from unittest.mock import mock_open, patch
from implementation import slugify, load_transliteration_data

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u",
    }

# Fixture to mock the file read
@pytest.fixture
def mock_file(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        yield

def test_load_transliteration_data(mock_file):
    data = load_transliteration_data()
    assert isinstance(data, dict)
    assert data["20320"] == "Ni "
    assert data["22909"] == "Hao "

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_basic_conversion(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_remove_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        assert slugify("Call me maybe", truncate=8) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("Hello World", truncate=1) is None

    def test_truncate_middle_word(self):
        assert slugify("Python is great", truncate=10) == "python-is"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_ignore_multiple_chars(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_string(self):
        assert slugify("Hello @World", ignore="@") == "hello-@world"

class TestSlugifyUnicode:
    def test_transliteration(self, mock_file):
        assert slugify("é") == "e"

    def test_multiple_unicode_chars(self, mock_file):
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignore(self, mock_file):
        assert slugify("你好", ignore="好") == "ni-好"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        assert slugify("@@@", ignore="@") == "@@@"

    def test_ignored_chars_with_truncate(self):
        assert slugify("Hello @World", ignore="@", truncate=8) == "hello-@"

    def test_mixed_case_with_ignore(self):
        assert slugify("StUdLy @CaPs", ignore="@", lowercase=False) == "StUdLy-@CaPs"