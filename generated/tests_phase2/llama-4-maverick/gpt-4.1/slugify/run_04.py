import json
import os
import pytest
from implementation import slugify

@pytest.fixture
def translit_map():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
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
    assert slugify("very long string that should be truncated", truncate=15) == "very-long"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")
    with pytest.raises(ValueError):
        slugify("test", separator=123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_mixed_language_input(translit_map):
    assert slugify("你好 world") == "ni-hao-world"
    assert slugify("你好 world", ignore=["你", "好"]) == "你好-world"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_punctuation_removal():
    assert slugify("foo, bar!") == "foo-bar"

def test_slugify_transliteration(translit_map):
    codepoint = list(translit_map.keys())[0]
    char = chr(int(codepoint))
    translit = translit_map[codepoint]
    assert slugify(char) == translit.strip().lower().replace(' ', '-')

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=3) == "a-b-c"

def test_slugify_ignore_edge_case():
    assert slugify("!@#$", ignore="!@#$") == "!@#$"

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!@#$") is None

    def test_only_whitespace(self):
        assert slugify("   ") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_character_with_punctuation(self):
        assert slugify("a!") == "a"

def test_slugify_normalization():
    assert slugify("café") == "cafe"

def test_slugify_combining_marks():
    assert slugify("café") == "cafe"