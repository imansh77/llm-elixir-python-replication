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
    assert slugify("This is a test", truncate=5) == "this"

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
    with pytest.raises(TypeError):
        slugify("test", ignore={"a": 1})

def test_slugify_transliteration():
    assert slugify("école") == "ecole"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("!foo!bar!", separator="!") == "foo!bar"

def test_slugify_repeated_separators():
    assert slugify("foo  bar") == "foo-bar"
    assert slugify("foo---bar", separator="-") == "foo-bar"

def test_slugify_separator_only_slug():
    assert slugify("!@#$", separator="-") is None
    assert slugify("   ", separator="-") is None

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("\u0041\u0301") == "a"

def test_slugify_translit_map_loaded():
    path = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(path, encoding='utf-8') as f:
        translit_map = json.load(f)
    codepoint = list(translit_map.keys())[0]
    char = chr(int(codepoint))
    assert slugify(char) == translit_map[codepoint].strip()

class TestSlugifyEdgeCases:
    def test_small_truncate(self):
        assert slugify("This is a test", truncate=1) is None
        assert slugify("This is a test", truncate=2) == "th"

    def test_ignore_list(self):
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

    def test_ignore_str(self):
        assert slugify("foo, bar!", ignore=",") == "foo,-bar"

def test_slugify_mixed_language_input():
    assert slugify("你好 world") == "ni-hao-world"
    assert slugify("你好 world", ignore=["你", "好"]) == "你好-world"

def test_slugify_punctuation_removal():
    assert slugify("foo, bar!") == "foo-bar"
    assert slugify("foo, bar!", ignore="!") == "foo-bar!"