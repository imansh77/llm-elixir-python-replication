# tests/test_slugify.py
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

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="abc")

def test_slugify_invalid_ignore():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_transliteration():
    # Assuming "你好" transliterates to "ni hao"
    assert slugify("你好") == "ni-hao"

def test_slugify_mixed_language():
    # Test with mixed language input
    assert slugify("Hello 你好 World") == "hello-ni-hao-world"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_remove_punctuation():
    assert slugify("foo, bar!") == "foo-bar"

def test_slugify_preserve_ignored_punctuation():
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("café") == "cafe"

def test_slugify_transliteration_map():
    # Load the transliteration map directly to verify its usage
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        translit_map = json.load(f)
    char = chr(int(next(iter(translit_map))))
    assert slugify(char) == translit_map[str(ord(char))].strip()

class TestSlugifyEdgeCases:
    def test_small_truncate(self):
        assert slugify("a b c", truncate=1) is None
        assert slugify("a b c", truncate=2) == "a"

    def test_ignore_types(self):
        assert slugify("test", ignore="t") == "t"
        assert slugify("test", ignore=["t", "s"]) == "ts"

    def test_separator_in_words(self):
        assert slugify("foo-bar", separator="-") == "foo-bar"

    def test_empty_slug_after_truncation(self):
        assert slugify("longword", truncate=2) is None

def test_slugify_valid_utf8():
    # Assuming "é" is a valid UTF-8 character that transliterates correctly
    assert slugify("café") == "cafe"