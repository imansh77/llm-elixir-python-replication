import json
import pytest
from pathlib import Path
from implementation import slugify

@pytest.fixture
def translit_data():
    lookup_path = Path(__file__).parent / "slugify_data.json"
    with open(lookup_path, "r", encoding="utf-8") as f:
        return json.load(f)

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_default_separator():
    assert slugify("Hello World") == "hello-world"

def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_lowercase():
    assert slugify("Hello World", lowercase=True) == "hello-world"
    assert slugify("Hello World", lowercase=False) == "Hello-World"

def test_slugify_truncate():
    assert slugify("Hello World Again", truncate=10) == "hello-world"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_chars_list():
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_transliteration(translit_data):
    # Assuming "你" is in translit_data with value "Ni "
    assert slugify("你") == "ni"

def test_slugify_leading_trailing_whitespace():
    assert slugify("   Hello World   ") == "hello-world"

def test_slugify_repeated_whitespace():
    assert slugify("Hello   World") == "hello-world"

def test_slugify_mixed_language_input(translit_data):
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_combining_characters():
    assert slugify("café") == "cafe"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=2) == ""

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8".encode("latin1").decode("utf-8", errors="replace"))

def test_slugify_ignore_none():
    assert slugify("Hello, World!", ignore=None) == "hello-world"

def test_slugify_separator_none():
    with pytest.raises(TypeError):
        slugify("Hello World", separator=None)

class TestSlugifyEdgeCases:
    def test_empty_string_with_options(self):
        assert slugify("", separator="_", lowercase=False) is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_multiple_words(self):
        assert slugify("hello world again") == "hello-world-again"

    def test_punctuation(self):
        assert slugify("hello, world!") == "hello-world"

    def test_non_ascii(self):
        assert slugify("héllo wørld") == "hello-wrld"

    def test_ignore_multiple_chars(self):
        assert slugify("hello, world!", ignore=[",", "!"]) == "hello,-world!"

    def test_truncate_zero(self):
        assert slugify("hello world", truncate=0) == ""

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-1)