import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic_ascii():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_with_truncate():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("a b c d", truncate=3) == "a-b"
        assert slugify("a b c d", truncate=1) == "a"

def test_slugify_with_ignore():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello! World?", ignore="!") == "hello!-world"
        assert slugify("Hello! World?", ignore=["!", "?"]) == "hello!-world?"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("é") == "e"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_edge_cases():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("") is None
        assert slugify("!@#$%") is None
        assert slugify("   ") is None

def test_slugify_custom_separator():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("a b c", separator="_") == "a_b_c"
        assert slugify("a  b  c", separator="") == "abc"

def test_slugify_no_lowercase():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("UpperCase", lowercase=False) == "UpperCase"
        assert slugify("MiXeD CaSe", lowercase=False) == "MiXeD-CaSe"

def test_slugify_empty_after_processing():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("---") is None
        assert slugify("...", ignore="") is None