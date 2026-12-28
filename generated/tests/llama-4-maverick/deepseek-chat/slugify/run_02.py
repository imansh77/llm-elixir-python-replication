import json
import pytest
from implementation import slugify
from pathlib import Path
from unittest.mock import patch, mock_open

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
    with patch("pathlib.Path.open", mock_open(read_data=data)):
        yield

def test_slugify_default(mock_transliteration_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(mock_transliteration_file):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase(mock_transliteration_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate(mock_transliteration_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"

def test_slugify_ignore(mock_transliteration_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_empty_input(mock_transliteration_file):
    assert slugify("") is None

def test_slugify_punctuation_only_input(mock_transliteration_file):
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(mock_transliteration_file):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(mock_transliteration_file):
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate(mock_transliteration_file):
    assert slugify("This is a test", truncate=1) is None

def test_slugify_transliteration_data_missing():
    with patch("pathlib.Path.exists", return_value=False):
        assert slugify("école") == "école"

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8")

def test_slugify_ignore_string(mock_transliteration_file):
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_ignore_list(mock_transliteration_file):
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_no_alphanumeric(mock_transliteration_file):
    assert slugify("!@#$", ignore="!@#$") is None

def test_slugify_truncate_edge(mock_transliteration_file):
    assert slugify("ab", truncate=1) == "a"

def test_slugify_separator_edge(mock_transliteration_file):
    assert slugify("a b", separator="") == "ab"

def test_slugify_lowercase_edge(mock_transliteration_file):
    assert slugify("A", lowercase=True) == "a"

def test_slugify_final_validation(mock_transliteration_file):
    assert slugify("-") is None