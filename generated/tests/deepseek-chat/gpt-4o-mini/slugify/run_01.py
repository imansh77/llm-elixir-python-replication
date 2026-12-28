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
        assert slugify("你好，World") == "ni-hao-world"

def test_slugify_small_truncate():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=1) == "call"

def test_slugify_no_valid_characters():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("!!!") is None

def test_slugify_custom_separator_multiple():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo--bar", separator="_") == "foo_bar"

def test_slugify_lowercase_disabled():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

def test_slugify_truncate_exact_length():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=11) == "call-me"

def test_slugify_truncate_no_break_words():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=5) == "call"

def test_slugify_ignore_characters_not_in_input(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("Hello World", ignore=["你", "好"]) == "hello-world"

def test_slugify_unicode_normalization(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("éclair") == "eclair"

def test_slugify_multiple_separators():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("foo---bar") == "foo-bar"

def test_slugify_truncate_zero():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=0) is None

def test_slugify_truncate_negative():
    with patch('implementation.load_transliteration_data', return_value={}):
        assert slugify("Call me maybe", truncate=-1) is None