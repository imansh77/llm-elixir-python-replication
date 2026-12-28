import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def trans_map_file(tmp_path):
    trans_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / 'slugify_data.json'
    with file_path.open('w', encoding='utf-8') as f:
        json.dump(trans_map, f)
    return file_path

def test_slugify_default(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("") is None

def test_slugify_punctuation_only_input(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_ignore_list(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_ignore_string(trans_map_file, monkeypatch):
    monkeypatch.chdir(trans_map_file.parent)
    assert slugify("Hello, World!", ignore="HW") == "H-W"

def test_slugify_trans_map_missing(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_trans_map_invalid_json(monkeypatch, tmp_path):
    file_path = tmp_path / 'slugify_data.json'
    with file_path.open('w', encoding='utf-8') as f:
        f.write('Invalid JSON')
    monkeypatch.chdir(tmp_path)
    assert slugify("Hello, World!") == "hello-world"