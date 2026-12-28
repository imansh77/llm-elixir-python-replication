import json
from pathlib import Path
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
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

def test_slugify_default_options(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("你好，世界") == "ni-hao-shi-jie"
    assert slugify("Café au lait") == "cafe-au-lait"
    assert slugify("") is None
    assert slugify("!@#$%") is None

def test_slugify_custom_separator(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("Hello World", separator="_") == "hello_world"
    assert slugify("a  b  c", separator="") == "abc"

def test_slugify_lowercase_option(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("Über", lowercase=False) == "Uber"

def test_slugify_truncate_option(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("one two three", truncate=3) == "one"
    assert slugify("a b c", truncate=1) is None

def test_slugify_ignore_option(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("a!b?c", ignore="!?") == "a!b?c"
    assert slugify("a!b?c", ignore=["!", "?"]) == "a!b?c"

def test_slugify_mixed_options(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("  Héllö  Wörld!  ", separator=".", lowercase=False, truncate=10) == "Hello.Worl"
    assert slugify("a b c d e", separator="+", truncate=5) == "a+b+c"

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)
    with pytest.raises(TypeError):
        slugify(None)