import json
import pytest
from implementation import slugify
from unittest.mock import patch, mock_open

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_load_transliteration_data(transliteration_data):
    mock_file = mock_open(read_data=json.dumps(transliteration_data))
    with patch("builtins.open", mock_file):
        from implementation import load_transliteration_data
        data = load_transliteration_data()
        assert data == transliteration_data

def test_slugify_type_error():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_default_separator():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_str():
    assert slugify("Hello, World!", ignore="l") == "hello-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["l", "o"]) == "hello-world"

def test_slugify_mixed_language_input(transliteration_data):
    with patch("implementation.TRANSLITERATION_DATA", transliteration_data):
        assert slugify("你好") == "ni-hao"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_truncate_small_value():
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_truncate_exact_length():
    assert slugify("foo bar", truncate=7) == "foo-bar"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!@#$%^&*()") is None

    def test_only_whitespace(self):
        assert slugify("   ") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_non_ascii_characters(self, transliteration_data):
        with patch("implementation.TRANSLITERATION_DATA", transliteration_data):
            assert slugify("你好") == "ni-hao"

def test_slugify_invalid_truncate_value():
    with pytest.raises(TypeError):
        slugify("Hello, World!", truncate="10")

def test_slugify_invalid_ignore_value():
    with pytest.raises(TypeError):
        slugify("Hello, World!", ignore=123)