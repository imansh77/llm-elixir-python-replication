# test_slugify.py
import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def transliteration_data():
    data_path = Path("slugify_data.json")
    if data_path.exists():
        with open(data_path, encoding="utf-8") as f:
            return json.load(f)
    return {}

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"  # Assuming "你" and "好" are in transliteration_data
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_small_truncate():
    assert slugify("foo bar", truncate=1) is None
    assert slugify("foo bar", truncate=2) == "fo"

def test_slugify_ignore_chars():
    assert slugify("Hello, World!", ignore="l") == "helllo-world"
    assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("\u0041\u0301") == "a"  # Á (A with acute)

def test_slugify_final_validation():
    assert slugify("---") is None
    assert slugify("!@#") is None

def test_slugify_truncate_edge_case():
    assert slugify("foo-bar-baz", truncate=7) == "foo-bar"
    assert slugify("foo-bar-baz", truncate=8) == "foo-bar"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="HW") == "Hello-World"