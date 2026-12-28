import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

@pytest.fixture
def mock_transliteration_data():
    return {
        20320: "Ni ",
        22909: "Hao ",
        233: "e"
    }

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%") is None

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_unicode_with_ignore(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("你好", ignore="你") == "你-hao"

def test_slugify_truncate_too_small():
    assert slugify("Hello World", truncate=1) is None

def test_slugify_multiple_ignored_chars():
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_slugify_leading_trailing_separators():
    assert slugify("---test---", separator="-") == "test"

def test_slugify_non_default_separator():
    assert slugify("hello world", separator="_") == "hello_world"

def test_slugify_mixed_case_with_lowercase_false():
    assert slugify("PyThOn Is CoOl", lowercase=False) == "PyThOn-Is-CoOl"

def test_slugify_complex_unicode(mock_transliteration_data):
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
        assert slugify("é你好") == "eni-hao"

def test_slugify_ignore_list_instead_of_str():
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_slugify_no_valid_chars_after_processing():
    assert slugify("???", ignore=[]) is None

def test_slugify_truncate_exact_length():
    assert slugify("one two three", truncate=7) == "one-two"

def test_slugify_combined_whitespace_and_punctuation():
    assert slugify("  a  ,  b  .  c  !  ") == "a-b-c"