# test_implementation.py
import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data():
    with open('slugify_data.json', 'r', encoding='utf-8') as file:
        return json.load(file)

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

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"
    assert slugify("你好", ignore=["你", "好"]) == "你好"

def test_slugify_small_truncate():
    assert slugify("this is a test", truncate=1) is None
    assert slugify("this is a test", truncate=2) == "this"

def test_slugify_unicode_transliteration(transliteration_data):
    for codepoint, transliteration in transliteration_data.items():
        char = chr(int(codepoint))
        assert slugify(char) == transliteration.strip().lower().replace(" ", "-")

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_valid_ignore_types():
    assert slugify("test", ignore="t") == "t"
    assert slugify("test", ignore=["t"]) == "t"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=3) == "a-b"
    assert slugify("a b c", truncate=1) == "a"

def test_slugify_slug_with_only_separator():
    assert slugify("   ", separator="-") == ""

def test_slugify_non_ascii_input():
    assert slugify("Crème Brûlée") == "creme-brulee"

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

    def test_whitespace(self):
        assert slugify("   hello   world  ") == "hello-world"

    def test_non_ascii(self):
        assert slugify("hëllö wørld") == "hello-world"

    def test_ignore_characters(self):
        assert slugify("hello, world!", ignore=[",", "!"]) == "hello,-world!"