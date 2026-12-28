import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

# Test basic slugification
def test_basic_slugification(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

# Test edge cases
def test_edge_cases(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("") is None
        assert slugify("  ") is None
        assert slugify("...") is None
        assert slugify("  foo   bar  ") == "foo-bar"

# Test truncation
def test_truncation(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Hello World", truncate=3) == "hel"
        assert slugify("Hello World", truncate=1) == "h"

# Test ignore characters
def test_ignore_characters(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("$100", ignore=["$"]) == "$100"

# Test unicode transliteration
def test_unicode_transliteration(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("é") == "e"
        assert slugify("你好") == "ni-hao"

# Test file loading error
def test_file_loading_error():
    with patch('builtins.open', mock_open()) as mocked_file:
        mocked_file.side_effect = FileNotFoundError
        with pytest.raises(FileNotFoundError):
            slugify("test")

# Test various separators
def test_separators(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("a b c", separator="_") == "a_b_c"
        assert slugify("a b c", separator="") == "abc"
        assert slugify("a b c", separator=" ") == "a b c"

# Test mixed input
def test_mixed_input(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("123 abc") == "123-abc"
        assert slugify("a!@#b$%^c") == "a-b-c"