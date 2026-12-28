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
    with open(file_path, "w", encoding="utf-8") as f:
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

def test_unicode_transliteration(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("你好，世界") == "ni-hao-shi-jie"

def test_ignored_characters(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_empty_input(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("") is None

def test_punctuation_only(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("!@#$%") is None

def test_whitespace_handling(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("  foo   bar  ") == "foo-bar"

def test_truncate_too_small(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("Hello World", truncate=1) is None

def test_custom_separator(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

def test_ignore_single_string(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("foo!bar", ignore="!") == "foo!bar"

def test_mixed_alphanumeric_with_ignored(mock_transliteration_data, monkeypatch):
    monkeypatch.chdir(mock_transliteration_data.parent)
    assert slugify("a1!b2@c3", ignore="@") == "a1b2@c3"

def test_file_not_found_error(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        slugify("test")