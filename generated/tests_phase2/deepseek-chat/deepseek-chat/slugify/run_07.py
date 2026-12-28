import json
from pathlib import Path
import pytest
from implementation import slugify

@pytest.fixture
def mock_translit_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return file_path

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("hello\tworld\npython") == "hello-world-python"

def test_slugify_custom_separator():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"
    assert slugify("hello world", separator="...") == "hello...world"

def test_slugify_case_handling():
    assert slugify("UpperCase", lowercase=False) == "UpperCase"
    assert slugify("UpperCase", lowercase=True) == "uppercase"
    assert slugify("MIXED case", lowercase=False) == "MIXED-case"

def test_slugify_truncation():
    assert slugify("one two three", truncate=3) == "one"
    assert slugify("one two three", truncate=7) == "one-two"
    assert slugify("one two three", truncate=100) == "one-two-three"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("hello!world", ignore=["!"]) == "hello!world"
    assert slugify("test@test", ignore=["@"]) == "test@test"

def test_slugify_transliteration(mock_translit_data, monkeypatch):
    monkeypatch.chdir(mock_translit_data.parent)
    assert slugify("你好") == "ni-hao"
    assert slugify("éclair") == "eclair"

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)
    with pytest.raises(TypeError):
        slugify(None)
    with pytest.raises(TypeError):
        slugify([])

def test_slugify_edge_cases():
    assert slugify("a") == "a"
    assert slugify("a b c", truncate=1) == "a"
    assert slugify("a-b-c", separator="+") == "a+b+c"
    assert slugify("---a---b---c---") == "a-b-c"