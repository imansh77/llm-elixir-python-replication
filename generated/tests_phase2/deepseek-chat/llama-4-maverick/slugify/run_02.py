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

def test_basic_slugification(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("Hello, World!") == "hello-world"

def test_empty_separator(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_preserve_case(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_truncation(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_ignore_characters(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_empty_input(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("") is None

def test_punctuation_only(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("!@#$%^&*()") is None

def test_whitespace_handling(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("  foo   bar  ") == "foo-bar"

def test_unicode_transliteration(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("é") == "e"

def test_very_small_truncate(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("Hello World", truncate=1) is None

def test_multiple_ignored_chars(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_custom_separator(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("hello world", separator="_") == "hello_world"

def test_ignore_list_vs_string(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("a!b@c#", ignore="!@") == "a!b@c"