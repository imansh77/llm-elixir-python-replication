import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "232": "e",
    }

# Fixture to mock the file loading
@pytest.fixture
def mock_file(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=mock_transliteration_data):
            yield mock_file

def test_slugify_basic(mock_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string(mock_file):
    assert slugify("") is None

def test_slugify_punctuation_only(mock_file):
    assert slugify("!@#$%") is None

def test_slugify_custom_separator(mock_file):
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_no_lowercase(mock_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_unicode_transliteration(mock_file):
    assert slugify("éè") == "ee"

def test_slugify_leading_trailing_spaces(mock_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_separators(mock_file):
    assert slugify("foo---bar") == "foo-bar"

def test_slugify_mixed_language(mock_file):
    assert slugify("你好Hello") == "ni-haohello"

def test_slugify_truncate_too_small(mock_file):
    assert slugify("Hello World", truncate=1) is None

def test_slugify_ignore_multiple_chars(mock_file):
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_slugify_separator_empty_string(mock_file):
    assert slugify("Hello World", separator="") == "helloworld"

def test_slugify_ignore_separator_char(mock_file):
    assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

def test_slugify_complex_unicode(mock_file):
    assert slugify("Mëtàl Hëàd") == "metal-head"

def test_slugify_all_ignored_chars(mock_file):
    assert slugify("!!!", ignore="!") == "!!!"

def test_slugify_truncate_mid_word(mock_file):
    assert slugify("hello world", truncate=8) == "hello"