# test_implementation.py
import json
import pytest
from implementation import slugify
from unittest.mock import patch, mock_open

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_load_transliteration_data(transliteration_data):
    mock_file = mock_open(read_data=json.dumps(transliteration_data))
    with patch('builtins.open', mock_file):
        from implementation import load_transliteration_data
        data = load_transliteration_data()
        assert data == transliteration_data

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    with patch('implementation.TRANSLITERATION_DATA', transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_ignore_multiple_characters():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) == ""
    assert slugify("a b c", truncate=2) == "a"

def test_slugify_separator_edge_case():
    assert slugify("a b c", separator="") == "abc"

def test_slugify_invalid_utf8_input():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8 \udcff")

def test_slugify_ignore_non_string():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_truncate_non_int():
    with pytest.raises(TypeError):
        slugify("test", truncate="not an int")

class TestSlugifyEdgeCases:
    def test_empty_ignore(self):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"

    def test_ignore_as_string(self):
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_truncate_zero(self):
        assert slugify("Hello World", truncate=0) == ""

    def test_separator_as_empty_string(self):
        assert slugify("Hello World", separator="") == "helloworld"