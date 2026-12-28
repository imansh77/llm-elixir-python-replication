import json
import os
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
    assert slugify("very long string that needs truncation", truncate=15) == "very-long"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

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
    with pytest.raises(TypeError):
        slugify("test", ignore={"key": "value"})

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="string")

def test_slugify_transliteration():
    # Assuming '你好' transliterates to 'ni hao'
    assert slugify("你好") == "ni-hao"

def test_slugify_repeated_separators():
    assert slugify("foo  bar") == "foo-bar"
    assert slugify("foo---bar", separator="-") == "foo-bar"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo bar  ") == "foo-bar"
    assert slugify("-foo-bar-", separator="-") == "foo-bar"

def test_slugify_mixed_language():
    # Test with a mix of English and a language that requires transliteration
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_punctuation_removal():
    assert slugify("foo!bar") == "foobar"
    assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

def test_slugify_unicode_normalization():
    # Test with Unicode characters that normalize differently
    assert slugify("café") == "cafe"

def test_slugify_data_file():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        data = json.load(f)
    assert isinstance(data, dict)
    for key, value in data.items():
        assert isinstance(key, str)
        assert isinstance(value, str)
        try:
            int(key)
        except ValueError:
            pytest.fail(f"Key '{key}' is not a valid decimal Unicode codepoint")

class TestSlugifyEdgeCases:
    def test_very_small_truncate(self):
        assert slugify("long string", truncate=1) is None
        assert slugify("long string", truncate=2) is None

    def test_ignore_list(self):
        assert slugify("foo!bar", ignore=["!", "o"]) == "foo!bar"

    def test_ignore_string(self):
        assert slugify("foo!bar", ignore="!") == "foo!bar"