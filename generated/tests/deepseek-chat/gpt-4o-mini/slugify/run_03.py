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

def test_slugify_basic_conversion(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_preserve_case(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=3) == "cal"

def test_slugify_ignore_chars(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("") is None
        assert slugify("  ") is None
        assert slugify(",./!@#") is None

def test_slugify_whitespace_handling(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("é") == "e"
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"

def test_slugify_custom_separator(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("hello world", separator="_") == "hello_world"

def test_slugify_with_ignored_punctuation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("hello!world", ignore=["!"]) == "hello!world"

def test_slugify_invalid_transliteration_file(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data='{')):
        with pytest.raises(json.JSONDecodeError):
            slugify("test")