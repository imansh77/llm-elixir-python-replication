import json
import pytest
from implementation import slugify, load_transliteration_data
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
        data = load_transliteration_data('slugify_data.json')
        assert data == transliteration_data

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("Hello, World!", separator="_") == "hello_world"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate():
    assert slugify("This is a test", truncate=1) is None
    assert slugify("This is a test", truncate=2) == "this"

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8 \udcff")

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"
    assert slugify("Hello, World!", ignore=",!") == "hello,-world!"

def test_slugify_transliteration(transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=transliteration_data):
        assert slugify("你好é") == "ni-hao-e"

class TestSlugifyEdgeCases:
    def test_punctuation_only(self):
        assert slugify("!@#$") is None

    def test_repeated_whitespace(self):
        assert slugify("foo   bar") == "foo-bar"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo bar  ") == "foo-bar"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_non_ascii(self, transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=transliteration_data):
            assert slugify("你好") == "ni-hao"

def test_slugify_return_type():
    assert isinstance(slugify("Hello, World!"), str)
    assert slugify("") is None