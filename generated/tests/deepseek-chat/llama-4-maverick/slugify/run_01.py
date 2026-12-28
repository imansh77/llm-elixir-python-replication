import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest
from implementation import slugify

@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }

@pytest.fixture(autouse=True)
def setup_transliteration_data(monkeypatch, mock_transliteration_data):
    monkeypatch.setattr(
        "implementation.TRANSLITERATION_DATA",
        mock_transliteration_data,
    )

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%") is None

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_single_char():
    assert slugify("éclair", ignore="é") == "éclair"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo    bar") == "foo-bar"

def test_slugify_mixed_language():
    assert slugify("你好") == "ni-hao"

def test_slugify_truncate_too_small():
    assert slugify("hello world", truncate=1) is None

def test_slugify_truncate_exact_length():
    assert slugify("hello world", truncate=11) == "hello-world"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_ignore_multiple_chars():
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_slugify_separator_in_ignore():
    assert slugify("a-b-c", ignore="-") == "a-b-c"

def test_slugify_all_ignored_chars():
    assert slugify("!!!", ignore="!") == "!!!"

def test_slugify_ignore_nonexistent_chars():
    assert slugify("abc", ignore="!@#") == "abc"

def test_slugify_truncate_mid_word():
    assert slugify("hello world", truncate=8) == "hello"

def test_slugify_custom_separator_multichar():
    assert slugify("a b c", separator="...") == "a...b...c"

def test_slugify_whitespace_separator():
    assert slugify("a-b-c", separator=" ") == "a b c"

def test_slugify_no_valid_chars_after_ignore():
    assert slugify("!!!", ignore="!") == "!!!"

def test_slugify_ignore_empty_list():
    assert slugify("a!b@c#", ignore=[]) == "abc"

def test_slugify_ignore_none():
    assert slugify("a!b@c#", ignore=None) == "abc"

def test_slugify_transliteration_not_found():
    assert slugify("Ω") == ""

def test_slugify_transliteration_found():
    assert slugify("é") == "e"

def test_slugify_combined_diacritics():
    assert slugify("café") == "cafe"

def test_slugify_empty_after_transliteration():
    assert slugify("Ω") == ""

def test_slugify_ignore_special_chars():
    assert slugify("a*b*c", ignore="*") == "a*b*c"

def test_slugify_truncate_empty_result():
    assert slugify("hello world", truncate=0) is None