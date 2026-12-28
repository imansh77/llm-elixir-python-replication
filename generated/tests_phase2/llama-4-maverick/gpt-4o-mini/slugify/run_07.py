import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file)
    return file_path

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input():
    assert slugify("你好 World") == "ni-hao-world"

def test_slugify_small_truncate_value():
    assert slugify("This is a test", truncate=1) is None
    assert slugify("This is a test", truncate=2) == "this"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore=",!") == "hello,-world!"

def test_load_transliteration_data(transliteration_data):
    from implementation import load_transliteration_data
    assert load_transliteration_data(transliteration_data) == {"20320": "Ni ", "22909": "Hao ", "233": "e"}

def test_slugify_transliteration(transliteration_data, monkeypatch):
    monkeypatch.chdir(transliteration_data.parent)
    assert slugify("你好é") == "ni-hao-e"