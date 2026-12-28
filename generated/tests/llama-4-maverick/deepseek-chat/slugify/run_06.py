# test_implementation.py
import pytest
import json
import os
from implementation import slugify

@pytest.fixture
def translit_data():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "slugify_data.json")
    with open(data_path, encoding='utf-8') as f:
        return json.load(f)

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_simple_string():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Hello, World!", separator="_") == "hello_world"
    assert slugify("Hello, World!", separator="") == "helloworld"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a very long string", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_mixed_language_input(translit_data):
    # Assuming "你好" is transliterated to "ni hao"
    assert slugify("你好 World!") == "ni-hao-world"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_transliteration(translit_data):
    char = chr(int(list(translit_data.keys())[0]))
    translit = translit_data[list(translit_data.keys())[0]].strip()
    assert slugify(char) == translit.lower().replace(" ", "-")

def test_slugify_invalid_truncate():
    assert slugify("Hello", truncate=-1) == "hello"
    assert slugify("Hello", truncate=0) == "hello"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_no_translit_data():
    # Mock the file not found scenario
    original_open = open
    def mock_open(*args, **kwargs):
        if args[0].endswith("slugify_data.json"):
            raise FileNotFoundError
        return original_open(*args, **kwargs)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr("builtins.open", mock_open)
        from implementation import slugify
        assert slugify("é") == "é"

def test_slugify_unicode_normalization():
    # Test with a character that has multiple forms
    assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_very_small_truncate(self):
        assert slugify("Hello World", truncate=1) is None

    def test_punctuation_only_with_ignore(self):
        assert slugify("!@#$", ignore="!@#$") == "!@#$"

    def test_empty_string_with_options(self):
        assert slugify("", separator="_", lowercase=False) is None