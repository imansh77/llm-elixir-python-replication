import json
from pathlib import Path
import pytest
from implementation import slugify

@pytest.fixture
def mock_translit_data(tmp_path):
    """Create a mock transliteration data file."""
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return file_path

def test_slugify_basic_ascii(mock_translit_data):
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_empty_input(mock_translit_data):
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling(mock_translit_data):
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("hello\tworld\npython") == "hello-world-python"

def test_slugify_unicode_transliteration(mock_translit_data):
    assert slugify("你好") == "ni-hao"
    assert slugify("é") == "e"
    assert slugify("ü") == "u"

def test_slugify_ignore_chars(mock_translit_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Call me @maybe", ignore="@") == "call-me-@maybe"

def test_slugify_truncation(mock_translit_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("a b c d e", truncate=3) == "a-b"
    assert slugify("abcde", truncate=1) == ""

def test_slugify_custom_separator(mock_translit_data):
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"

def test_slugify_case_handling(mock_translit_data):
    assert slugify("UpperCase", lowercase=False) == "UpperCase"
    assert slugify("UpperCase", lowercase=True) == "uppercase"

def test_slugify_combined_features(mock_translit_data):
    assert slugify("  Héllö Wörld!  ", separator="+", lowercase=False, truncate=10) == "Hello+World"
    assert slugify("Ignore @these chars", ignore="@", separator=".") == "ignore.@these.chars"