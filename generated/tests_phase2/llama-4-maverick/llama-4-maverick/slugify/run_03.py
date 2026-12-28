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
    assert slugify("你好") == "ni-hao"
    assert slugify("你好", ignore=["你", "好"]) == "你好"

def test_slugify_small_truncate():
    assert slugify("this is a test", truncate=1) is None
    assert slugify("this is a test", truncate=2) == "this"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_invalid_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_truncate_invalid_type():
    with pytest.raises(TypeError):
        slugify("test", truncate="invalid")

class TestSlugifyEdgeCases:
    def test_slugify_ignore_list(self):
        assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

    def test_slugify_ignore_string(self):
        assert slugify("Hello, World!", ignore="HW") == "Hello-World"

    def test_slugify_truncate_zero(self):
        assert slugify("test", truncate=0) is None

    def test_slugify_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

def test_slugify_transliteration(transliteration_data):
    for codepoint, transliteration in transliteration_data.items():
        char = chr(int(codepoint))
        assert slugify(char) == transliteration.strip().lower().replace(" ", "-")