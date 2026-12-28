import json
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file)
    return str(file_path)

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input():
    assert slugify("你好世界") == "ni-hao-shi-jie"

def test_slugify_small_truncate_value():
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_transliteration_data(tmp_path, monkeypatch):
    data = {
        "233": "e"
    }
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file)
    monkeypatch.chdir(tmp_path)
    assert slugify("é") == "e"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="HW") == "Hello-World"

def test_slugify_truncate_with_separator():
    assert slugify("Call me maybe", truncate=8) == "call-me"

def test_slugify_lowercase_with_non_alphanumeric():
    assert slugify("Foo-Bar!", lowercase=True) == "foo-bar"

def test_slugify_non_ascii_input():
    assert slugify("Crème Brûlée") == "creme-brulee"