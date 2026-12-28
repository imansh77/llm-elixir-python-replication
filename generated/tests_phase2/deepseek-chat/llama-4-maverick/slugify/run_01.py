import json
import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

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

def test_slugify_with_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("a b c d", truncate=1) == "a"

def test_slugify_with_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello! World?", ignore="!?") == "hello!-world?"

def test_slugify_edge_cases():
    assert slugify("") is None
    assert slugify("  ") is None
    assert slugify("...") is None
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("---") is None

def test_slugify_with_custom_separator():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"
    assert slugify("hello world", separator="++") == "hello++world"

def test_slugify_mixed_language(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("你好") == "ni-hao"
        assert slugify("é") == "e"
        assert slugify("你 好") == "ni-hao"

def test_slugify_truncate_edge_cases():
    assert slugify("a b c", truncate=0) is None
    assert slugify("a b c", truncate=1) == "a"
    assert slugify("abc", truncate=2) == "ab"
    assert slugify("a b c", truncate=2) == "a"

def test_slugify_returns_none_for_invalid():
    assert slugify("...") is None
    assert slugify("--") is None
    assert slugify("  ") is None
    assert slugify("\n\t") is None

def test_slugify_preserves_ignored_chars():
    assert slugify("hello!world", ignore="!") == "hello!world"
    assert slugify("hello@world", ignore=["@"]) == "hello@world"
    assert slugify("$hello$", ignore="$") == "$hello$"

def test_slugify_complex_ignored_chars():
    assert slugify("a!b@c#d", ignore="!@#") == "a!b@c#d"
    assert slugify("a!b@c#d", ignore=["!", "@"]) == "a!b@c-d"