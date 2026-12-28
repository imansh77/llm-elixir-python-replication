import json
import pytest
from implementation import slugify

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
    assert slugify("this is a test", truncate=7) == "this-is"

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

def test_slugify_mixed_language_input():
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate_value():
    assert slugify("this is a test", truncate=1) is None
    assert slugify("this is a test", truncate=2) is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_str():
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_transliteration_data(tmp_path):
    transliteration_data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(transliteration_data, file)
    original_file_path = "slugify_data.json"
    try:
        import os
        os.replace(file_path, original_file_path)
        assert slugify("你好é") == "ni-hao-e"
    finally:
        os.replace(original_file_path, file_path)

class TestSlugifyEdgeCases:
    def test_slugify_single_character(self):
        assert slugify("a") == "a"

    def test_slugify_single_word(self):
        assert slugify("hello") == "hello"

    def test_slugify_multiple_words(self):
        assert slugify("hello world") == "hello-world"

    def test_slugify_punctuation(self):
        assert slugify("hello, world!") == "hello-world"

def test_slugify_normalization():
    assert slugify("café") == "cafe"

def test_slugify_combining_characters():
    assert slugify("e\u{0301}") == "e"