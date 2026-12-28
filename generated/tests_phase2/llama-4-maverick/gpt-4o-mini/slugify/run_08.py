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
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("ab c", truncate=2) == "ab"

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8 \udcff")

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"
    assert slugify("foo, bar!", ignore=["!", ","]) == "foo,-bar!"

def test_slugify_transliteration(transliteration_data):
    for codepoint, transliteration in transliteration_data.items():
        char = chr(int(codepoint))
        assert slugify(char) == slugify(transliteration).lower()

class TestSlugifyEdgeCases:
    def test_repeated_whitespace(self):
        assert slugify("foo   bar") == "foo-bar"

    def test_punctuation_only(self):
        assert slugify("!@#$") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_non_ascii(self):
        assert slugify("école") == "ecole"

def test_slugify_options_combination():
    assert slugify("Hello, World!", separator="_", lowercase=False, truncate=10) == "Hello_World"