# test_implementation.py
import pytest
import json
import unicodedata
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
    assert slugify("This is a long string", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language():
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_unicode_transliteration():
    transliteration_map = json.load(open('slugify_data.json', 'r', encoding='utf-8'))
    char = chr(int(list(transliteration_map.keys())[0]))
    assert slugify(char) == transliteration_map[str(ord(char))].strip()

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=2) == "a"

def test_slugify_ignore_type():
    assert slugify("Hello, World!", ignore="l") == "heo-word"
    assert slugify("Hello, World!", ignore=["l", "o"]) == "he-wrd"

def test_slugify_invalid_truncate():
    assert slugify("Hello World", truncate=-1) == "hello-world"
    assert slugify("Hello World", truncate=0) == "hello-world"

class TestSlugifyEdgeCases:
    def test_empty_ignore(self):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"

    def test_none_ignore(self):
        assert slugify("Hello, World!", ignore=None) == "hello-world"

    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_non_string_ignore(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)

def test_slugify_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("\u0041\u0301") == "a"

def test_slugify_category_handling():
    # Test handling of different Unicode categories
    assert slugify("Hello123") == "hello123"
    assert slugify("Hello World!") == "hello-world"

def test_slugify_transliteration_map():
    # Ensure the transliteration map is loaded correctly
    assert slugify("你") == "ni"