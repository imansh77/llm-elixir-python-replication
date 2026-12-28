import json
import os
import pytest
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
    assert slugify("very long string that needs truncation", truncate=15) == "very-long"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_mixed_language_input():
    assert slugify("你好 world") == "ni-hao-world"
    assert slugify("你好 world", ignore=["你", "好"]) == "你好-world"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_punctuation_removal():
    assert slugify("foo, bar!") == "foo-bar"
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_transliteration():
    assert slugify("éclair") == "eclair"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=3) == "a-b-c"

def test_slugify_ignore_list():
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"
    assert slugify("foo, bar!", ignore=",!") == "foo,-bar!"

def test_slugify_transliteration_map():
    # Mocking the transliteration map is not allowed, so we test its usage indirectly
    assert slugify("你好") == "ni-hao"

def test_slugify_unicode_normalization():
    # Test with a Unicode character that has multiple forms
    assert slugify("\u0041\u0301") == "a"

def test_slugify_slug_strip_separator():
    assert slugify("  foo  ", separator="-") == "foo"
    assert slugify("-foo-", separator="-") == "foo"

def test_slugify_no_valid_slug():
    assert slugify("!@#$") is None
    assert slugify("") is None

def test_slugify_truncate_zero():
    assert slugify("foo bar", truncate=0) == "foo-bar"

def test_slugify_ignore_none():
    assert slugify("foo, bar!") == "foo-bar"

def test_slugify_separator_empty_string():
    assert slugify("foo bar", separator="") == "foobar"