import json
import pytest
from implementation import slugify
from pathlib import Path
import unicodedata

@pytest.fixture
def translit_map():
    lookup_file = Path("slugify_data.json")
    if lookup_file.exists():
        with open(lookup_file, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {}

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$") is None

def test_slugify_simple_string():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Hello, World!", separator="_") == "hello_world"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_transliteration(translit_map):
    for codepoint, translit in translit_map.items():
        char = chr(int(codepoint))
        assert slugify(char) == translit.strip().lower().replace(" ", "-")

def test_slugify_mixed_language(translit_map):
    mixed_string = "Hello 你好 World!"
    expected = "hello-ni-hao-world"
    assert slugify(mixed_string) == expected

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_consecutive_separators():
    assert slugify("foo--bar") == "foo-bar"

def test_slugify_truncate_edge_case():
    assert slugify("foo bar baz", truncate=3) is None

def test_slugify_ignore_multiple_chars():
    assert slugify("foo!@#bar", ignore=["!", "@", "#"]) == "foo!@#bar"

def test_slugify_invalid_truncate_value():
    assert slugify("foo bar", truncate=0) == "foo-bar"

def test_slugify_ignore_non_string_input():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_separator_non_string_input():
    with pytest.raises(TypeError):
        slugify("test", separator=123)

def test_slugify_input_not_string():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_unicode_normalization():
    # Test with a character that has multiple forms
    char = "ä"
    normalized_char = unicodedata.normalize("NFKC", char)
    assert slugify(char) == slugify(normalized_char)

def test_slugify_ignore_char_normalization():
    char = "ä"
    normalized_char = unicodedata.normalize("NFKC", char)
    assert slugify("test" + char, ignore=[char]) == slugify("test" + normalized_char, ignore=[char])