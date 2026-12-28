import json
from pathlib import Path
import pytest
from implementation import slugify

@pytest.fixture
def mock_slugify_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return str(data_path)

def test_slugify_basic(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_no_lowercase(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("") is None

def test_slugify_punctuation_only(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mlugify_data).parent)
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_unicode_transliteration(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("é") == "e"

def test_slugify_truncate_too_small(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("hello world", truncate=1) is None

def test_slugify_custom_separator(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("hello world", separator="_") == "hello_world"

def test_slugify_mixed_ignore(mock_slugify_data, monkeypatch):
    monkeypatch.chdir(Path(mock_slugify_data).parent)
    assert slugify("hello!world", ignore="!") == "hello!world"

def test_slugify_missing_data_file(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        slugify("test")