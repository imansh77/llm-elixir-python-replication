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
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language():
    with patch("implementation.load_transliteration_data", return_value=mock_transliteration_data()):
        assert slugify("你好") == "ni-hao"

def test_slugify_truncate_small():
    assert slugify("Call me maybe", truncate=1) == "call"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_ignore_multiple_chars():
    assert slugify("Hello, World!", ignore=["o", "l"]) == "hello-world"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_truncate_exact_length():
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_no_break():
    assert slugify("Hello World", truncate=5) == "hello"

def test_slugify_ignore_separator():
    assert slugify("Hello-World", ignore=["-"]) == "hello-world"

def test_slugify_non_ascii():
    with patch("implementation.load_transliteration_data", return_value=mock_transliteration_data()):
        assert slugify("é") == "e"

def test_slugify_complex_input():
    assert slugify("This is a test: 123!@#", separator="+", lowercase=False) == "This+is+a+test+123"

def test_slugify_truncate_with_ignore():
    assert slugify("Hello World", truncate=5, ignore=["o"]) == "hello"

def test_slugify_no_transliteration_needed():
    assert slugify("Hello World") == "hello-world"

def test_slugify_truncate_zero():
    assert slugify("Hello World", truncate=0) is None

def test_slugify_truncate_negative():
    assert slugify("Hello World", truncate=-1) is None