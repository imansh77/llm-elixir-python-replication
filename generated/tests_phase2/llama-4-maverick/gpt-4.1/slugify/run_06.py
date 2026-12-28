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
    assert slugify("this is a test", truncate=5) == "this"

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

def test_slugify_truncate_invalid_value():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="abc")

def test_slugify_mixed_language_input(translit_map):
    input_str = "你好，世界"
    expected = "ni-hao-shi-jie"
    assert slugify(input_str) == expected

def test_slugify_repeated_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_leading_trailing_whitespace():
    assert slugify("   foo bar   ") == "foo-bar"

def test_slugify_repeated_separators():
    assert slugify("foo  bar", separator="-") == "foo-bar"

def test_slugify_unicode_normalization():
    input_str = "café"
    expected = "cafe"
    assert slugify(input_str) == expected

def test_slugify_transliteration(translit_map):
    input_str = "é"
    codepoint = str(ord("é"))
    expected = translit_map.get(codepoint, "e")
    assert slugify(input_str) == expected.lower()

def test_slugify_ignore_punctuation():
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"
    assert slugify("foo, bar!") == "foo-bar"

def test_slugify_truncate_word_boundary():
    assert slugify("this is a test", truncate=7) == "this-is"
    assert slugify("this is a test", truncate=8) == "this-is-a"

def test_slugify_cleaned_slug_empty():
    assert slugify("!@#$", ignore=None) is None

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$") is None

    def test_small_truncate_value(self):
        assert slugify("this is a test", truncate=1) is None

    def test_ignore_all_characters(self):
        assert slugify("test", ignore="test") == "test"

def test_slugify_valid_utf8():
    # Assuming "你好" is valid UTF-8
    assert slugify("你好") == "ni-hao"

def test_slugify_invalid_utf8():
    # This test is not directly applicable as Python str is always valid UTF-8
    # However, we can test surrogate pairs or invalid Unicode code points
    with pytest.raises(UnicodeError):
        slugify("\udcff")  # Invalid Unicode code point