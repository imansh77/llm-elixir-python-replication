# test_implementation.py
import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data():
    with open('slugify_data.json', 'r', encoding='utf-8') as f:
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
    input_string = "你好，世界"
    expected_output = "ni-hao-shi-jie"
    assert slugify(input_string) == expected_output.lower()

def test_slugify_unicode_transliteration(transliteration_data):
    input_string = "é"
    codepoint = str(ord("é"))
    expected_output = transliteration_data.get(codepoint, "e")
    assert slugify(input_string) == expected_output.lower()

def test_slugify_truncate_edge_case():
    assert slugify("this is a test", truncate=1) is None
    assert slugify("test", truncate=4) == "test"

def test_slugify_ignore_multiple_characters():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_non_string():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

class TestSlugifyEdgeCases:
    def test_empty_ignore(self):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"

    def test_ignore_as_string(self):
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_truncate_zero(self):
        assert slugify("test", truncate=0) is None

    def test_separator_as_empty_string(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_non_ascii_input():
    assert slugify(" Crème Brûlée") == "creme-brulee"

def test_slugify_non_alphanumeric_characters():
    assert slugify("foo@bar.com") == "foobarcom"

def test_slugify_multiple_separators():
    assert slugify("foo  bar   baz") == "foo-bar-baz"