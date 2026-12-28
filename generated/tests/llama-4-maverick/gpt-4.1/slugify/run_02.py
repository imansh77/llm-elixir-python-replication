# test_implementation.py
import json
import os
import pytest
from implementation import slugify
from unittest.mock import patch, mock_open

@pytest.fixture
def translit_map():
    return {
        "233": "e",
        "20320": "Ni ",
        "22909": "Hao "
    }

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
    assert slugify("a b c d e", truncate=3) is None

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)
    with pytest.raises(TypeError):
        slugify("foo", ignore=123)

def test_slugify_separator_validation():
    with pytest.raises(ValueError):
        slugify("foo", separator="")
    with pytest.raises(ValueError):
        slugify("foo", separator=123)

def test_slugify_truncate_validation():
    with pytest.raises(ValueError):
        slugify("foo", truncate=0)
    with pytest.raises(ValueError):
        slugify("foo", truncate=-1)
    with pytest.raises(ValueError):
        slugify("foo", truncate="abc")

def test_slugify_ignore_validation():
    with pytest.raises(TypeError):
        slugify("foo", ignore=123)

def test_translit_map_loading():
    with patch('builtins.open', new_callable=mock_open, read_data=json.dumps({"123": "abc"})):
        with patch('os.path.dirname', return_value=''):
            _load_translit_map = __import__('implementation')._load_translit_map
            assert _load_translit_map() == {"123": "abc"}

def test_translit_map_file_not_found():
    with patch('builtins.open', side_effect=FileNotFoundError()):
        with patch('os.path.dirname', return_value=''):
            _load_translit_map = __import__('implementation')._load_translit_map
            with pytest.raises(RuntimeError, match='slugify_data.json not found'):
                _load_translit_map()

def test_translit_map_invalid_json():
    with patch('builtins.open', new_callable=mock_open, read_data='Invalid JSON'):
        with patch('os.path.dirname', return_value=''):
            _load_translit_map = __import__('implementation')._load_translit_map
            with pytest.raises(RuntimeError, match='slugify_data.json is not a valid JSON file'):
                _load_translit_map()

def test_slugify_mixed_language_input(translit_map):
    with patch('implementation._TRANSLIT_MAP', translit_map):
        assert slugify("你好 world") == "ni-hao-world"

def test_slugify_repeated_separators():
    assert slugify("foo  bar") == "foo-bar"
    assert slugify("foo   bar   baz") == "foo-bar-baz"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo bar  ") == "foo-bar"
    assert slugify("-foo-bar-") == "foo-bar"  # after cleaning

def test_slugify_unicode_normalization():
    # Test with a character that has different normalization forms
    assert slugify("\u00C5ngstrom") == "angstrom"  # Å (U+00C5) normalizes to Angstrom

def test_slugify_transliteration_recursion(translit_map):
    translit_map["22909"] = "\u20320"  # Hao transliterates to "你"
    with patch('implementation._TRANSLIT_MAP', translit_map):
        assert slugify("你 Hao") == "ni-ni"

def test_slugify_ignore_in_transliteration(translit_map):
    with patch('implementation._TRANSLIT_MAP', translit_map):
        assert slugify("你", ignore=["你"]) == "你"
        assert slugify("é", ignore=["é"]) == "é"

def test_slugify_cleaning_after_transliteration(translit_map):
    translit_map["233"] = "e!"  # é transliterates to "e!"
    with patch('implementation._TRANSLIT_MAP', translit_map):
        assert slugify("é") == "e"  # ! is cleaned