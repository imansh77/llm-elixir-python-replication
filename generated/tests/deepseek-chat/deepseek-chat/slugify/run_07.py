import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

@pytest.fixture
def mock_translit_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_characters():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_translit_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_translit_data))):
        assert slugify("你好") == "ni-hao"

def test_slugify_truncate_small_value():
    assert slugify("Hello World", truncate=1) == "h"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_no_translit_file():
    with patch("builtins.open", side_effect=FileNotFoundError):
        assert slugify("Hello, World!") == "hello-world"

def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_no_lowercase():
    assert slugify("Hello World", lowercase=False) == "Hello-World"

def test_slugify_truncate_exact_length():
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_longer_than_slug():
    assert slugify("Hello World", truncate=20) == "hello-world"

def test_slugify_ignore_multiple_characters():
    assert slugify("Hello, World!", ignore=["o", "d"]) == "hello-world"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_complex_input(mock_translit_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_translit_data))):
        assert slugify("你好, café!") == "ni-hao-cafe"