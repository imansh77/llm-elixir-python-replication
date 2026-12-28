import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def transliteration_data(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    original_dir = Path.cwd()
    Path.chdir(tmp_path)
    try:
        yield
    finally:
        Path.chdir(original_dir)

def test_slugify_default(transliteration_data):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(transliteration_data):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase(transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate(transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("this is a test", truncate=5) == "this"

def test_slugify_ignore(transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input(transliteration_data):
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好世界") == "ni-hao-shi-jie"

def test_slugify_leading_trailing_whitespace(transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(transliteration_data):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_punctuation_only_input(transliteration_data):
    assert slugify("!@#$%^&*()") is None

def test_slugify_ignore_str(transliteration_data):
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_file_not_found():
    with pytest.raises(FileNotFoundError):
        slugify("test")

def test_slugify_truncate_edge_case(transliteration_data):
    assert slugify("a b c", truncate=1) is None
    assert slugify("ab c", truncate=2) == "ab"

class TestSlugifyEdgeCases:
    def test_very_small_truncate(self, transliteration_data):
        assert slugify("long string here", truncate=2) == "long"

    def test_ignore_multiple_characters(self, transliteration_data):
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

    def test_separator_with_special_characters(self, transliteration_data):
        assert slugify("foo bar", separator="~!@#$") == "foo~!@#$bar"

def test_slugify_unicode_normalization(transliteration_data):
    # The character 'é' can be represented as a single codepoint or as 'e' followed by a combining acute accent.
    # NFKC normalization should handle this.
    assert slugify("café") == "cafe"