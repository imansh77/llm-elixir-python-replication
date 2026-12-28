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
    assert slugify("This is a long string", truncate=5) == "this"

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
    with pytest.raises(TypeError):
        slugify(None)

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("foo", separator="")
    with pytest.raises(ValueError):
        slugify("foo", separator=123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("foo", ignore=123)
    with pytest.raises(TypeError):
        slugify("foo", ignore={"a": "b"})

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("foo", truncate=0)
    with pytest.raises(ValueError):
        slugify("foo", truncate=-1)
    with pytest.raises(ValueError):
        slugify("foo", truncate="abc")

def test_slugify_transliteration():
    assert slugify("école") == "ecole"
    assert slugify("你好") == "ni-hao"

def test_slugify_leading_trailing_repeated_separators():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("---foo---bar---", separator="-") == "foo-bar"

def test_slugify_truncate_edge_cases():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=3) == "a-b"

def test_transliteration_map_loaded():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        translit_map = json.load(f)
    assert translit_map["233"] == "e"

class TestSlugifyEdgeCases:
    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_mixed_language_input(self):
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_ignore_list(self):
        assert slugify("foo, bar!", ignore=["!", ","]) == "foo,-bar!"

    def test_truncate_just_fits(self):
        assert slugify("a b c", truncate=5) == "a-b-c"

    def test_truncate_exact_length(self):
        assert slugify("abcdef", truncate=6) == "abcdef"

def test_slugify_normalization():
    assert slugify("café") == "cafe"