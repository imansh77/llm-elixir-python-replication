import json
import os
import pytest
from implementation import slugify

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
        slugify("foo", ignore={"a": 1})

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("foo", truncate=0)
    with pytest.raises(ValueError):
        slugify("foo", truncate=-1)
    with pytest.raises(ValueError):
        slugify("foo", truncate="abc")

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(translit_map):
    assert slugify("你好") == "ni-hao"
    assert slugify("你好", ignore=["你", "好"]) == "你好"

def test_slugify_transliteration(translit_map):
    for codepoint, translit in translit_map.items():
        char = chr(int(codepoint))
        assert slugify(char) == translit.strip().lower().replace(' ', '-')

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("\u0041\u0301") == "a"  # Á (A with acute)

class TestSlugifyEdgeCases:
    def test_small_truncate(self):
        assert slugify("a b c", truncate=1) is None
        assert slugify("a b c", truncate=2) == "a"

    def test_ignore_multiple_chars(self):
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

    def test_ignore_list(self):
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

    def test_separator_length(self):
        assert slugify("a b c", separator="--") == "a--b--c"