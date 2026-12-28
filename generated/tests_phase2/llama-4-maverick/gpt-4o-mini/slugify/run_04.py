import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {"233": "e", "20320": "Ni ", "22909": "Hao "}
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file)
    return file_path

def test_slugify_default(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("") is None

def test_slugify_punctuation_only_input(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("你好 world") == "ni-hao-world"

def test_slugify_small_truncate_value(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_ignore_list(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_string(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_unicode_transliteration(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("é你好") == "e-ni-hao"

def test_slugify_no_transliteration_data(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        slugify("Hello, World!")