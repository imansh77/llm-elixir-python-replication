import pytest
from unittest.mock import mock_open, patch
from implementation import slugify
import json

@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni",
        "22909": "Hao",
        "233": "e"
    }

def test_slugify_basic_conversion(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_input(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("") is None

def test_slugify_punctuation_only(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("?!@#$") is None

def test_slugify_custom_separator(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello, World!", separator="_") == "hello_world"

def test_slugify_case_preservation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("é") == "e"

def test_slugify_whitespace_handling(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_no_separator(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_multiple_ignored_chars(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("a@b#c", ignore=["@", "#"]) == "a@b#c"

def test_slugify_repeated_separators(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("hello---world") == "hello-world"

def test_slugify_leading_trailing_separators(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("-hello-world-") == "hello-world"

def test_slugify_extreme_truncation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Call me maybe", truncate=1) == ""

def test_slugify_unicode_normalization(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        input_str = "café".encode('utf-8').decode('latin-1')  # Forces non-normalized Unicode
        assert slugify(input_str) == "cafe"