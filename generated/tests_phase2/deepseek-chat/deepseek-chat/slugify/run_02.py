import pytest
from implementation import slugify
from unittest.mock import patch, mock_open
import json

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

# Test basic ASCII conversion
def test_basic_ascii_conversion():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

# Test empty input
def test_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

# Test whitespace handling
def test_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("hello\tworld\npython") == "hello-world-python"

# Test truncation
def test_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("short", truncate=10) == "short"

# Test ignore characters
def test_ignore_characters():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello! World?", ignore="!") == "hello!-world"
    assert slugify("Special@Chars", ignore=["@"]) == "special@chars"

# Test separator options
def test_separator_options():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"
    assert slugify("hello world", separator="...") == "hello...world"

# Test lowercase option
def test_lowercase_option():
    assert slugify("UpperCase", lowercase=True) == "uppercase"
    assert slugify("UpperCase", lowercase=False) == "UpperCase"

# Test with mock transliteration data
def test_transliteration(mock_transliteration_data):
    with patch("implementation._load_transliteration_data", return_value=mock_transliteration_data):
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"
        assert slugify("é") == "e"
        assert slugify("你好") == "ni-hao"

# Test edge cases
def test_edge_cases():
    assert slugify("a") == "a"
    assert slugify("a", truncate=1) == "a"
    assert slugify("a b", truncate=1) == "a"
    assert slugify("a b c", truncate=2) == "a"
    assert slugify("a-b", ignore="-") == "a-b"

# Test no valid characters
def test_no_valid_characters():
    assert slugify("???", ignore="") is None
    assert slugify("---", ignore="") is None
    assert slugify("...", ignore="") is None

# Test mixed input
def test_mixed_input():
    assert slugify("Hello 你好 World!") == "hello-ni-hao-world"
    assert slugify("Résumé") == "resume"
    assert slugify("M&M's", ignore="&") == "m&ms"