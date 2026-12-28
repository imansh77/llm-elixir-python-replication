import json
from pathlib import Path
import pytest
from implementation import slugify

@pytest.fixture
def mock_transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return file_path

def test_basic_slugification(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_truncation(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"

def test_ignored_characters(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello! World?", ignore="!") == "hello!-world"

def test_edge_cases(mock_transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("") is None
    assert slugify("!@#$%") is None
    assert slugify("你好") == "ni-hao"

def test_unicode_transliteration(mock_transliteration_data):
    assert slugify("é") == "e"
    assert slugify("你") == "ni"
    assert slugify("好") == "hao"

def test_custom_separator(mock_transliteration_data):
    assert slugify("a b c", separator="_") == "a_b_c"
    assert slugify("x y z", separator="") == "xyz"

def test_case_preservation(mock_transliteration_data):
    assert slugify("UpperCase", lowercase=False) == "UpperCase"
    assert slugify("LowerCase", lowercase=True) == "lowercase"

def test_empty_after_truncation(mock_transliteration_data):
    assert slugify("abc", truncate=1) is None
    assert slugify("a b c", truncate=2) == "a"