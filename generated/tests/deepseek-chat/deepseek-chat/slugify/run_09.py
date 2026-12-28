import pytest
import json
from pathlib import Path
from unittest.mock import mock_open, patch

from implementation import slugify

# Fixture for creating a mock slugify_data.json
@pytest.fixture
def mock_slugify_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }

@pytest.fixture
def mock_file(mock_slugify_data):
    with patch("pathlib.Path.exists", return_value=True):
        with patch("builtins.open", mock_open(read_data=json.dumps(mock_slugify_data))):
            yield

@pytest.fixture
def mock_file_not_found():
    with patch("pathlib.Path.exists", return_value=False):
        yield

def test_basic_slugify(mock_file):
    assert slugify("Hello, World!") == "hello-world"

def test_empty_string(mock_file):
    assert slugify("") is None

def test_punctuation_only(mock_file):
    assert slugify("!@#$") is None

def test_custom_separator(mock_file):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_preserve_case(mock_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_truncation(mock_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_ignore_characters(mock_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_unicode_transliteration(mock_file):
    assert slugify("é") == "e"

def test_whitespace_handling(mock_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_mixed_input(mock_file):
    assert slugify("Hello 你好 World") == "hello-ni-hao-world"

def test_multiple_separators(mock_file):
    assert slugify("one.two three") == "one-two-three"

def test_truncate_to_zero(mock_file):
    assert slugify("test", truncate=0) is None

def test_truncate_to_one(mock_file):
    assert slugify("test", truncate=1) == "t"

def test_truncate_with_ignored_chars(mock_file):
    assert slugify("a b c d", ignore="b", truncate=3) == "a-b"

def test_separator_in_ignore(mock_file):
    assert slugify("a-b", ignore="-") == "a-b"

def test_non_default_separator_in_ignore(mock_file):
    assert slugify("a*b", separator="*", ignore="*") == "a*b"

def test_file_not_found(mock_file_not_found):
    with pytest.raises(FileNotFoundError):
        slugify("test")