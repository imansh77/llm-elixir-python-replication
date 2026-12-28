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
    assert slugify("this is a test", truncate=5) == "this"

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

def test_slugify_mixed_language_input():
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_unicode_transliteration():
    transliteration_map = json.load(open('slugify_data.json', 'r', encoding='utf-8'))
    char = chr(int(list(transliteration_map.keys())[0]))
    assert slugify(char) == transliteration_map[list(transliteration_map.keys())[0]].strip()

def test_slugify_truncate_edge_case():
    assert slugify("this is a test", truncate=1) is None

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_invalid_truncate():
    assert slugify("this is a test", truncate=0) == "this-is-a-test"
    assert slugify("this is a test", truncate=-1) == "this-is-a-test"

def test_slugify_normalization():
    # Test with a character that has multiple forms
    char = 'é'
    normalized = unicodedata.normalize('NFKD', char)
    assert slugify(char) == slugify(normalized)

class TestSlugifyEdgeCases:
    def test_empty_ignore(self):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"
        assert slugify("Hello, World!", ignore="") == "hello-world"

    def test_none_ignore(self):
        assert slugify("Hello, World!", ignore=None) == "hello-world"

def test_slugify_type_checking():
    with pytest.raises(TypeError):
        slugify(123)

    with pytest.raises(TypeError):
        slugify("test", separator=123)

    with pytest.raises(TypeError):
        slugify("test", lowercase="true")

    with pytest.raises(TypeError):
        slugify("test", truncate="10")

    with pytest.raises(TypeError):
        slugify("test", ignore=123)