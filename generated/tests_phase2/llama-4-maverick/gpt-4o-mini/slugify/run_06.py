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
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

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

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_transliteration(transliteration_data):
    codepoint = list(transliteration_data.keys())[0]
    char = chr(int(codepoint))
    transliterated_char = transliteration_data[codepoint]
    assert slugify(char) == transliterated_char.strip().lower()

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("Hello", ignore=123)

def test_slugify_truncate_non_integer():
    with pytest.raises(TypeError):
        slugify("Hello", truncate="abc")

class TestSlugifyEdgeCases:
    def test_slugify_single_character(self):
        assert slugify("a") == "a"

    def test_slugify_single_word(self):
        assert slugify("hello") == "hello"

    def test_slugify_multiple_words(self):
        assert slugify("hello world") == "hello-world"

    def test_slugify_separator_only(self):
        assert slugify("-", separator="-") == "-"

def test_slugify_separator_replacement():
    assert slugify("foo---bar", separator="-") == "foo-bar"