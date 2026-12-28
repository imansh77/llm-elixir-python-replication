import json
import pytest
from pathlib import Path
from unittest.mock import patch, mock_open
from implementation import slugify

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

@pytest.fixture
def mock_transliteration_file(transliteration_data):
    with patch('pathlib.Path.exists', return_value=True), \
         patch('builtins.open', new_callable=mock_open, read_data=json.dumps(transliteration_data)):
        yield

def test_slugify_default(mock_transliteration_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(mock_transliteration_file):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(mock_transliteration_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_transliteration_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(mock_transliteration_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_file):
    assert slugify("") is None

def test_slugify_punctuation_only_input(mock_transliteration_file):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(mock_transliteration_file):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(mock_transliteration_file):
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate_value(mock_transliteration_file):
    assert slugify("this is a test", truncate=5) == "this"

def test_slugify_ignore_list(mock_transliteration_file):
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_ignore_string(mock_transliteration_file):
    assert slugify("Hello, World!", ignore="H") == "Hello-world"

def test_slugify_file_not_found():
    with patch('pathlib.Path.exists', return_value=False):
        with pytest.raises(FileNotFoundError):
            slugify("Hello, World!")

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator_type(mock_transliteration_file):
    with pytest.raises(TypeError):
        slugify("Hello, World!", separator=123)

def test_slugify_invalid_lowercase_type(mock_transliteration_file):
    with pytest.raises(TypeError):
        slugify("Hello, World!", lowercase="True")

def test_slugify_invalid_truncate_type(mock_transliteration_file):
    with pytest.raises(TypeError):
        slugify("Hello, World!", truncate="10")

def test_slugify_invalid_ignore_type(mock_transliteration_file):
    with pytest.raises(TypeError):
        slugify("Hello, World!", ignore=123)