# test_implementation.py
import pytest
import json
from implementation import slugify, load_transliteration_data

@pytest.fixture
def transliteration_data():
    return load_transliteration_data()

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
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_transliteration(transliteration_data):
    assert slugify("école") == "ecole"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) == ""

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8 \udcff")

def test_load_transliteration_data(transliteration_data):
    assert isinstance(transliteration_data, dict)
    assert all(isinstance(k, int) and isinstance(v, str) for k, v in transliteration_data.items())

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_multiple_words(self):
        assert slugify("hello world") == "hello-world"

    def test_punctuation(self):
        assert slugify("hello, world!") == "hello-world"

    def test_non_ascii(self):
        assert slugify("héllo") == "hello"

    def test_ignore_non_ascii(self):
        assert slugify("héllo", ignore=["é"]) == "h\u00e9llo"

class TestSlugifyOptions:
    def test_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_lowercase(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_truncate(self):
        assert slugify("hello world", truncate=5) == "hello"

    def test_ignore(self):
        assert slugify("hello, world!", ignore=[","]) == "hello,-world"