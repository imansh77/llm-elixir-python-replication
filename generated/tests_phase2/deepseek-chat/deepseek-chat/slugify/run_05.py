import pytest
from implementation import slugify
from unittest.mock import mock_open, patch
import json

@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic_ascii():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("leading and trailing  ", separator="_") == "leading_and_trailing"

def test_slugify_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("tiny", truncate=1) is None

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Keep $ signs", ignore=["$"]) == "keep-$-signs"
    assert slugify("Special@chars", ignore=["@"]) == "special@chars"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("你好") == "ni-hao"
        assert slugify("éclair") == "eclair"

def test_slugify_mixed_case_preservation():
    assert slugify("Keep CASE", lowercase=False) == "Keep-CASE"
    assert slugify("MiXeD CaSe", lowercase=True) == "mixed-case"

def test_slugify_custom_separator():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("separate words", separator="") == "separatewords"

def test_slugify_edge_cases():
    assert slugify("a") == "a"
    assert slugify("a b c", truncate=1) == "a"
    assert slugify("a b c", truncate=2) == "a"
    assert slugify("a b c", truncate=3) == "a-b"