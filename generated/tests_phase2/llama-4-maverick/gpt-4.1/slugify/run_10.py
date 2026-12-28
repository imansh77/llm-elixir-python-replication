# tests/test_slugify.py
import json
import os
import pytest
from implementation import slugify
import unicodedata

@pytest.fixture
def translit_map():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        return json.load(f)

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
    assert slugify("a b c d e", truncate=3) is None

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

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")
    with pytest.raises(ValueError):
        slugify("test", separator=123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)
    with pytest.raises(TypeError):
        slugify("test", ignore={"a": 1})

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="abc")

def test_slugify_unicode_transliteration(translit_map):
    test_str = "éàü"
    expected = ""
    for char in test_str:
        codepoint = str(ord(char))
        if codepoint in translit_map:
            expected += translit_map[codepoint]
    normalized = unicodedata.normalize('NFKC', test_str)
    assert slugify(test_str, lowercase=False) == slugify(normalized, lowercase=False)

def test_slugify_leading_trailing_repeated_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(translit_map):
    test_str = "你好 world"
    expected = ""
    for char in test_str:
        if char.isalnum() or char.isspace():
            expected += char
        else:
            codepoint = str(ord(char))
            if codepoint in translit_map:
                expected += translit_map[codepoint]
    expected = expected.strip().replace(" ", "-").lower()
    assert slugify(test_str) == expected

def test_slugify_ignore_multiple_chars():
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("ab c", truncate=2) == "ab"

def test_slugify_normalization():
    # Test with a character that has multiple forms
    test_str = "ä"
    normalized = unicodedata.normalize('NFKC', test_str)
    assert slugify(test_str) == slugify(normalized)

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$") is None

    def test_whitespace_only(self):
        assert slugify("   ") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_character_punctuation(self):
        assert slugify("!") is None

def test_slugify_consistency_with_translit_map(translit_map):
    test_str = "é"
    codepoint = str(ord("é"))
    if codepoint in translit_map:
        expected = translit_map[codepoint].strip().lower()
        assert slugify(test_str) == expected.replace(" ", "-")