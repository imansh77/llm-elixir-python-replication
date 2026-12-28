import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mocking the transliteration data file
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic_string():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("") is None

def test_slugify_punctuation_only():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("*?!") is None

def test_slugify_custom_separator():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_preserve_case():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_truncate_too_small():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("Call me maybe", truncate=1) is None

def test_slugify_ignore_chars():
    with patch('builtins.open', mock_open(read_data='{"20320": "Ni", "22909": "Hao"}')):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_whitespace_normalization():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_transliteration(mock_transliteration_data):
    mock_json = json.dumps(mock_transliteration_data)
    with patch('builtins.open', mock_open(read_data=mock_json)):
        assert slugify("é") == "e"

def test_slugify_mixed_language(mock_transliteration_data):
    mock_json = json.dumps(mock_transliteration_data)
    with patch('builtins.open', mock_open(read_data=mock_json)):
        assert slugify("你好") == "ni-hao"

def test_slugify_ignore_multiple_chars():
    with patch('builtins.open', mock_open(read_data='{"20320": "Ni", "22909": "Hao"}')):
        assert slugify("你好你好", ignore=["你", "好"]) == "你好你好"

def test_slugify_non_ignored_chars_removed():
    with patch('builtins.open', mock_open(read_data='{}')):
        assert slugify("a!b?c", ignore=["a"]) == "abc"