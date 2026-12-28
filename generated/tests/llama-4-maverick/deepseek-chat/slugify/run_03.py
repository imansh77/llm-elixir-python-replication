import json
import pytest
from pathlib import Path
from unittest.mock import patch, mock_open
from implementation import slugify

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

@pytest.fixture
def mock_transliteration_file(transliteration_data):
    data = json.dumps(transliteration_data)
    with patch("pathlib.Path.exists", return_value=True), \
         patch("builtins.open", mock_open(read_data=data)):
        yield

def test_slugify_default(mock_transliteration_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(mock_transliteration_file):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(mock_transliteration_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_transliteration_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(mock_transliteration_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_file):
    assert slugify("") is None

def test_slugify_punctuation_only_input(mock_transliteration_file):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(mock_transliteration_file):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(mock_transliteration_file):
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate_value(mock_transliteration_file):
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_transliteration(mock_transliteration_file):
    assert slugify("é") == "e"

def test_slugify_ignore_list(mock_transliteration_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_str(mock_transliteration_file):
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_file_not_found():
    with patch("pathlib.Path.exists", return_value=False):
        with pytest.raises(FileNotFoundError):
            slugify("Hello, World!")

class TestSlugifyEdgeCases:
    def test_slugify_truncate_exact_length(self, mock_transliteration_file):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_slugify_truncate_shorter_than_separator(self, mock_transliteration_file):
        assert slugify("foo", truncate=1) == "foo"

    def test_slugify_ignore_non_alphanumeric(self, mock_transliteration_file):
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_slugify_multiple_ignore(self, mock_transliteration_file):
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"