# test_implementation.py
import json
import pytest
from unittest.mock import patch, mock_open
from implementation import slugify, load_transliteration_data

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
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore():
    transliteration_data = {"65292": ","}
    with patch('implementation.load_transliteration_data', return_value=transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("") is None

def test_slugify_punctuation_only_input():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate_value():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=2) == ""

def test_slugify_transliteration(transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=transliteration_data):
        assert slugify("你") == "ni"

def test_slugify_unicode_normalization():
    with patch('implementation.load_transliteration_data', return_value={"233": "e"}):
        assert slugify("é") == "e"

def test_slugify_ignore_list():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello, World!", ignore=["H", "W"]) == "hello-world"

def test_slugify_ignore_string():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello, World!", ignore="HW") == "hello-world"