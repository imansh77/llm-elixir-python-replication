import pytest
from implementation import slugify
from unittest.mock import mock_open, patch
import json

@pytest.fixture
def mock_translit_map():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

@pytest.fixture
def mock_slugify_data(mock_translit_map):
    return json.dumps(mock_translit_map)

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo    bar") == "foo-bar"

def test_slugify_mixed_language(mock_slugify_data):
    with patch("builtins.open", mock_open(read_data=mock_slugify_data)):
        assert slugify("你好") == "ni-hao"

def test_slugify_truncate_small():
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_ignore_multiple_chars():
    assert slugify("Hello, World!", ignore=["o", "l"]) == "helloo-world"

def test_slugify_no_translit_file():
    with patch("pathlib.Path.exists", return_value=False):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_normalization():
    assert slugify("café") == "cafe"

def test_slugify_consecutive_separators():
    assert slugify("foo--bar") == "foo-bar"

def test_slugify_truncate_exact_length():
    assert slugify("Call me maybe", truncate=8) == "call-me"

def test_slugify_truncate_longer_than_slug():
    assert slugify("Call me maybe", truncate=20) == "call-me-maybe"

def test_slugify_ignore_empty_list():
    assert slugify("Hello, World!", ignore=[]) == "hello-world"

def test_slugify_ignore_single_char():
    assert slugify("Hello, World!", ignore="o") == "helloo-world"

def test_slugify_truncate_zero():
    assert slugify("Call me maybe", truncate=0) is None

def test_slugify_truncate_negative():
    assert slugify("Call me maybe", truncate=-1) is None