import pytest
from unittest.mock import mock_open, patch

from implementation import slugify

# Sample transliteration data for testing
SAMPLE_TRANSLITERATION_DATA = {
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e"
}

@pytest.fixture
def mock_transliteration_data():
    with patch('builtins.open', mock_open(read_data=json.dumps(SAMPLE_TRANSLITERATION_DATA))):
        yield

def test_slugify_basic_ascii(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Python is great") == "python-is-great"

def test_slugify_custom_separator(mock_transliteration_data):
    assert slugify("Hello World", separator="_") == "hello_world"
    assert slugify("Space separated", separator="") == "spaceseparated"

def test_slugify_case_sensitive(mock_transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("MiXeD CaSe", lowercase=True) == "mixed-case"

def test_slugify_truncation(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("Short", truncate=3) == "sho"
    assert slugify("abc", truncate=1) == "a"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    # Test with Chinese characters from sample data
    assert slugify("你好") == "ni-hao"
    assert slugify("é") == "e"
    assert slugify("你好 World") == "ni-hao-world"

def test_slugify_ignore_chars(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Special@Chars", ignore=["@"]) == "special@chars"

def test_slugify_empty_input(mock_transliteration_data):
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%^") is None

def test_slugify_whitespace_handling(mock_transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("multiple    spaces") == "multiple-spaces"

def test_slugify_edge_cases(mock_transliteration_data):
    # Test with very small truncate values
    assert slugify("abc", truncate=0) is None
    assert slugify("a b", truncate=1) == "a"
    
    # Test with only ignored characters
    assert slugify("@", ignore=["@"]) == "@"
    assert slugify("@@@", ignore=["@"]) == "@@@"