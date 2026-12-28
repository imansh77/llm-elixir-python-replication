# test_implementation.py
import json
import os
import pytest
from implementation import slugify
from unittest.mock import patch, mock_open

@pytest.fixture
def translit_map():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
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
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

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
        slugify("test", ignore={"a": "b"})

def test_slugify_transliteration(translit_map):
    with patch('builtins.open', new=mock_open(read_data=json.dumps(translit_map))):
        with patch('os.path.join', return_value='slugify_data.json'):
            from implementation import _load_transliteration_map
            _TRANSLIT_MAP = _load_transliteration_map()
            assert slugify("你好", separator="-") == "ni-hao"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_truncate_edge_case():
    assert slugify("a b c", truncate=1) is None
    assert slugify("a b c", truncate=3) == "a-b"

def test_slugify_ignore_multiple_chars():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_str():
    assert slugify("Hello, World!", ignore="!,") == "hello,-world!"