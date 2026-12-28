# test_slugify.py
import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data():
    with open("slugify_data.json", "r", encoding="utf-8") as file:
        return json.load(file)

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("Hello World", separator="_") == "hello_world"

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

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_str():
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("ab c", truncate=2) == "ab"

def test_slugify_separator_in_input():
    assert slugify("foo-bar", separator="_") == "foo_bar"

def test_slugify_ignore_characters():
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"