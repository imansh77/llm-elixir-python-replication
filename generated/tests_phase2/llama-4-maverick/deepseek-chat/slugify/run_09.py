import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def transliteration_data():
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    data_path = Path("slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    yield
    data_path.unlink()

def test_slugify_default(transliteration_data):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(transliteration_data):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(transliteration_data):
    assert slugify("") is None

def test_slugify_punctuation_only_input(transliteration_data):
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace(transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(transliteration_data):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate_value(transliteration_data):
    assert slugify("very long string", truncate=1) == ""

def test_slugify_transliteration(transliteration_data):
    assert slugify("é") == "e"

def test_slugify_ignore_list(transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_string(transliteration_data):
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_file_not_found():
    data_path = Path("slugify_data.json")
    if data_path.exists():
        data_path.unlink()
    with pytest.raises(FileNotFoundError):
        slugify("Hello, World!")

def test_slugify_truncate_edge_case(transliteration_data):
    assert slugify("a b c", truncate=3) == "a-b"

def test_slugify_separator_edge_case(transliteration_data):
    assert slugify("a b c", separator="-") == "a-b-c"

class TestSlugifyEdgeCases:
    def test_slugify_single_character_input(self, transliteration_data):
        assert slugify("a") == "a"

    def test_slugify_single_character_input_with_ignore(self, transliteration_data):
        assert slugify("a", ignore="a") == "a"

    def test_slugify_empty_string_with_options(self, transliteration_data):
        assert slugify("", separator="_", lowercase=False) is None