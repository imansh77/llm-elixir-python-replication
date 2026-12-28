import pytest
from implementation import slugify
from unittest.mock import patch
import json
import os

# Fixture to mock the transliteration map
@pytest.fixture
def mock_transliteration_map():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

# Fixture to mock the file loading
@pytest.fixture
def mock_file_load(mock_transliteration_map):
    with patch('implementation._load_transliteration_map', return_value=mock_transliteration_map):
        yield

def test_slugify_basic(mock_file_load):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_file_load):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase(mock_file_load):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_file_load):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_file_load):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_file_load):
    assert slugify("") is None

def test_slugify_punctuation_only(mock_file_load):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_file_load):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_file_load):
    assert slugify("你好，World") == "ni-hao-world"

def test_slugify_truncate_too_small(mock_file_load):
    assert slugify("Hello World", truncate=1) is None

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("Hello World", separator="")

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("Hello World", truncate=0)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("Hello World", ignore=123)

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_unicode_normalization(mock_file_load):
    assert slugify("café") == "cafe"

def test_slugify_multiple_ignored_chars(mock_file_load):
    assert slugify("Hello! World?", ignore=["!", "?"]) == "hello!-world?"

def test_slugify_no_valid_characters(mock_file_load):
    assert slugify("!!!") is None

def test_slugify_truncate_exact_length(mock_file_load):
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_partial_word(mock_file_load):
    assert slugify("Hello World", truncate=7) == "hello"

def test_slugify_truncate_with_separator(mock_file_load):
    assert slugify("Hello World", truncate=5) == "hello"

def test_slugify_truncate_with_long_separator(mock_file_load):
    assert slugify("Hello World", separator="---", truncate=10) == "hello"

def test_slugify_truncate_with_long_separator_exact(mock_file_load):
    assert slugify("Hello World", separator="---", truncate=11) == "hello---world"

def test_slugify_truncate_with_long_separator_partial(mock_file_load):
    assert slugify("Hello World", separator="---", truncate=8) == "hello"

def test_slugify_truncate_with_long_separator_too_small(mock_file_load):
    assert slugify("Hello World", separator="---", truncate=2) is None