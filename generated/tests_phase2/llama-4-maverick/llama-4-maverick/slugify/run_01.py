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
    assert slugify("This is a test", truncate=5) == "this"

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
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_small_truncate_value():
    assert slugify("This is a test", truncate=1) is None
    assert slugify("This is a test", truncate=2) == "this"

def test_slugify_ignore_multiple_characters():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore=",!") == "hello,-world!"

def test_slugify_transliteration(transliteration_data):
    for codepoint, transliteration in transliteration_data.items():
        char = chr(int(codepoint))
        assert slugify(char) == slugify(transliteration).lower()

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_slug_contains_only_alphanumeric_and_separator():
    slug = slugify("Hello, World!")
    assert all(c.isalnum() or c == "-" for c in slug)

def test_slugify_slug_does_not_contain_punctuation_unless_ignored():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_only_separator(self):
        assert slugify("-", separator="-") is None

    def test_only_ignored_characters(self):
        assert slugify("!@#", ignore="!@#") == "!@#"

    def test_truncate_to_zero(self):
        assert slugify("Hello World", truncate=0) is None