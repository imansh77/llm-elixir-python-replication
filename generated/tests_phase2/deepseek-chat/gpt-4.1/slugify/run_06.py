import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Sample transliteration data for testing
TEST_TRANSLIT_DATA = {
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e",
    "252": "u",
}

@pytest.fixture
def mock_translit_data():
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=TEST_TRANSLIT_DATA):
            yield

def test_basic_slugification(mock_translit_data):
    assert slugify("Hello, World!") == "hello-world"

def test_empty_string(mock_translit_data):
    assert slugify("") is None

def test_punctuation_only(mock_translit_data):
    assert slugify("!@#$%") is None

def test_custom_separator(mock_translit_data):
    assert slugify("Hello World", separator="_") == "hello_world"

def test_empty_separator(mock_translit_data):
    assert slugify("Hello World", separator="") == "helloworld"

def test_lowercase_disabled(mock_translit_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_truncation(mock_translit_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_truncate_too_small(mock_translit_data):
    assert slugify("Hello", truncate=1) is None

def test_ignore_chars(mock_translit_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_ignore_as_list(mock_translit_data):
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_unicode_transliteration(mock_translit_data):
    assert slugify("éü") == "eu"

def test_whitespace_handling(mock_translit_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_repeated_separators(mock_translit_data):
    assert slugify("foo--bar") == "foo-bar"

def test_leading_trailing_separators(mock_translit_data):
    assert slugify("-foo-bar-") == "foo-bar"

def test_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")

def test_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_invalid_truncate_value():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)

def test_mixed_language(mock_translit_data):
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_combining_marks_removal(mock_translit_data):
    assert slugify("café") == "cafe"

def test_no_valid_chars_after_processing(mock_translit_data):
    assert slugify("???", ignore="") is None

def test_truncate_exact_length(mock_translit_data):
    assert slugify("one two three", truncate=7) == "one-two"