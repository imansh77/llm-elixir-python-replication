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
    assert slugify("foo!bar", ignore="!") == "foo!bar"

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
    with pytest.raises(TypeError):
        slugify("foo", separator=None)

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("foo", truncate=0)
    with pytest.raises(ValueError):
        slugify("foo", truncate=-1)
    with pytest.raises(TypeError):
        slugify("foo", truncate="abc")

def test_slugify_invalid_ignore():
    with pytest.raises(TypeError):
        slugify("foo", ignore=123)
    with pytest.raises(TypeError):
        slugify("foo", ignore={"a": 1})

def test_slugify_leading_trailing_repeated_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(translit_map):
    assert slugify("你好") == "ni-hao"
    assert slugify("你好", ignore=["你", "好"]) == "你好"

def test_slugify_punctuation_removal():
    assert slugify("foo!bar") == "foobar"
    assert slugify("foo!bar", ignore="!") == "foo!bar"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"
    assert slugify("café", ignore=["é"]) == "cafe"

def test_slugify_combining_marks_removal():
    assert slugify("café") == "cafe"
    assert slugify("café", ignore=["é"]) == "cafe"

def test_slugify_word_boundary_truncation():
    assert slugify("a b c d e", truncate=5) == "a-b-c"
    assert slugify("a b c d e", truncate=3) is None

def test_slugify_slug_strip_separator():
    assert slugify("-foo-bar-", separator="-") == "foo-bar"
    assert slugify("foo--bar", separator="-") == "foo-bar"