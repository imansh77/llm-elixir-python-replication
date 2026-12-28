import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_custom_separator():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_characters(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("") is None

def test_slugify_punctuation_only():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=1) == ""

def test_slugify_unicode_normalization(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("é") == "e"

def test_slugify_ignore_list(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_no_valid_characters():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("!@#$%^&*()") is None

def test_slugify_repeated_whitespace():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo   bar") == "foo-bar"

def test_slugify_custom_separator_multiple_characters():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo bar", separator="++") == "foo++bar"

def test_slugify_truncate_exact_length():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo bar", truncate=7) == "foo-bar"

def test_slugify_truncate_mid_word():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo bar", truncate=4) == "foo"