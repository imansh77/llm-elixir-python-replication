import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Mock transliteration data
MOCK_TRANSLITERATION_DATA = {
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e"
}

@pytest.fixture
def mock_transliteration_data():
    with patch('implementation.load_transliteration_data', return_value=MOCK_TRANSLITERATION_DATA):
        yield

def test_slugify_basic(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_transliteration_data):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false(mock_transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_characters(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_data):
    assert slugify("") is None

def test_slugify_punctuation_only(mock_transliteration_data):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_transliteration_data):
    assert slugify("你好，World") == "ni-hao-world"

def test_slugify_truncate_small_value(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=1) == ""

def test_slugify_custom_separator(mock_transliteration_data):
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_multiple_separators(mock_transliteration_data):
    assert slugify("Hello--World") == "hello-world"

def test_slugify_unicode_normalization(mock_transliteration_data):
    assert slugify("café") == "cafe"

def test_slugify_ignore_multiple_characters(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["o", "!"]) == "hello-world!"

def test_slugify_truncate_without_breaking_words(mock_transliteration_data):
    assert slugify("This is a long sentence", truncate=10) == "this-is"

def test_slugify_truncate_exact_length(mock_transliteration_data):
    assert slugify("This is a test", truncate=14) == "this-is-a-test"

def test_slugify_truncate_longer_than_slug(mock_transliteration_data):
    assert slugify("Short", truncate=10) == "short"

def test_slugify_ignore_characters_not_in_input(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["x", "y"]) == "hello-world"

def test_slugify_ignore_characters_with_separator(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["o", " "]) == "hell-world"

def test_slugify_truncate_zero(mock_transliteration_data):
    assert slugify("Hello, World!", truncate=0) == ""

def test_slugify_truncate_negative(mock_transliteration_data):
    assert slugify("Hello, World!", truncate=-1) == ""

def test_slugify_ignore_characters_with_truncate(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["o"], truncate=5) == "hell"