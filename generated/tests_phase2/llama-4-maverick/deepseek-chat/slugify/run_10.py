import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def translit_map():
    lookup_path = Path(__file__).parent / "slugify_data.json"
    with open(lookup_path, "r", encoding="utf-8") as f:
        return json.load(f)

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_default_separator(translit_map):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_custom_separator(translit_map):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false(translit_map):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(translit_map):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_characters(translit_map):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_leading_trailing_whitespace(translit_map):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_separator(translit_map):
    assert slugify("foo  bar") == "foo-bar"

def test_slugify_mixed_language_input(translit_map):
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_unicode_transliteration(translit_map):
    assert slugify("Crème Brûlée") == "creme-brulee"

def test_slugify_truncate_edge_case(translit_map):
    assert slugify("a b c d e", truncate=3) == ""

def test_slugify_ignore_list(translit_map):
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_string(translit_map):
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_no_transliteration(translit_map):
    # Character not in translit_map, should be ignored
    assert slugify("π") == ""

def test_slugify_combining_characters(translit_map):
    assert slugify("café") == "cafe"

def test_slugify_ascii_input(translit_map):
    assert slugify("hello world") == "hello-world"

def test_slugify_non_ascii_input(translit_map):
    assert slugify("hëllö wørld") == "hello-world"

def test_slugify_separator_collapse(translit_map):
    assert slugify("foo---bar") == "foo-bar"

def test_slugify_leading_trailing_separator(translit_map):
    assert slugify("-foo-bar-") == "foo-bar"

def test_slugify_truncate_with_separator(translit_map):
    assert slugify("a b c d", truncate=5, separator="-") == "a-b-c"

def test_slugify_ignore_and_transliterate(translit_map):
    assert slugify("你好 world", ignore=["你"]) == "你-hao-world"

def test_slugify_all_options(translit_map):
    assert slugify("你好 World!", separator="_", lowercase=False, truncate=10, ignore=["你"]) == "你_Hao_Wor"