import json
import pytest
from implementation import slugify
from pathlib import Path
from unittest.mock import patch, mock_open

@pytest.fixture
def translit_data():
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
    assert slugify("This is a long string", truncate=5) == "this"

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

def test_slugify_transliteration(translit_data):
    with patch('builtins.open', new_callable=mock_open, read_data=json.dumps(translit_data)):
        assert slugify("你好") == "ni-hao"

def test_slugify_translit_data_not_found():
    with patch('builtins.open', side_effect=FileNotFoundError()):
        assert slugify("Hello") == "hello"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(translit_data):
    with patch('builtins.open', new_callable=mock_open, read_data=json.dumps(translit_data)):
        assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_truncate_edge_case():
    assert slugify("foo bar", truncate=1) == "f"
    assert slugify("foo bar", truncate=3) == "foo"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_separator_edge_case():
    assert slugify("foo", separator="") == "foo"
    assert slugify("foo bar", separator="---") == "foo---bar"

def test_slugify_final_cleanup():
    assert slugify("-foo-") == "foo"
    assert slugify("---foo---") == "foo"