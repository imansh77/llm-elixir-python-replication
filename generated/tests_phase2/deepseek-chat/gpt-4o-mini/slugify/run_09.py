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

# Test basic ASCII conversion
def test_basic_ascii_conversion(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

# Test whitespace handling
def test_whitespace_handling(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("\tnew\nlines\r") == "new-lines"

# Test truncation
def test_truncation(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string", truncate=5) == "this"

# Test ignore characters
def test_ignore_characters(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("$100", ignore=["$"]) == "$100"

# Test Unicode transliteration
def test_unicode_transliteration(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("é") == "e"
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"

# Test empty/invalid input
def test_empty_invalid_input(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("") is None
        assert slugify("!@#$%") is None
        assert slugify("   ") is None

# Test custom separator
def test_custom_separator(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("a b c", separator="_") == "a_b_c"
        assert slugify("x y z", separator="") == "xyz"

# Test mixed input
def test_mixed_input(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("123 abc 你好") == "123-abc-ni-hao"