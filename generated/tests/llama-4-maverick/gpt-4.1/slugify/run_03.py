# test_implementation.py
import pytest
import json
import os
from implementation import slugify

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
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_mixed_language():
    assert slugify("你好世界") == "ni-hao-shi-jie"
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_punctuation():
    assert slugify("foo, bar!") == "foo-bar"
    assert slugify("foo, bar!", ignore=[","]) == "foo,-bar"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("---foo---bar---", separator="-") == "foo-bar"

def test_slugify_transliteration_map():
    # Mock the transliteration map
    original_map = implementation._TRANSLIT_MAP
    implementation._TRANSLIT_MAP = {"20320": "Ni ", "22909": "Hao "}
    assert slugify("你好") == "ni-hao"
    implementation._TRANSLIT_MAP = original_map

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("\u0041\u0301") == "a"

def test_slugify_truncate_edge_cases():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=3) == "a-b-c"

def test_slugify_ignore_edge_cases():
    assert slugify("foo, bar!", ignore="!,") == "foo,-bar!"
    assert slugify("foo, bar!", ignore=["!", ","]) == "foo,-bar!"

def test_slugify_separator_edge_cases():
    assert slugify("foo bar", separator="") == "foobar"
    assert slugify("foo bar", separator="---") == "foo---bar"