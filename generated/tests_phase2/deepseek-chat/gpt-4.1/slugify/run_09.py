import json
import os
import pytest
from implementation import slugify

@pytest.fixture
def translit_map(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(data_file)

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%") is None

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_unicode_transliteration(translit_map):
    assert slugify("é") == "e"
    assert slugify("你好") == "ni-hao"

def test_slugify_truncate_too_small():
    assert slugify("Hello World", truncate=1) is None

def test_slugify_leading_trailing_separators():
    assert slugify("-hello-world-") == "hello-world"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_slugify_invalid_truncate_value():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)

def test_slugify_mixed_chars():
    assert slugify("Résumé 2023") == "resume-2023"

def test_slugify_ignore_multiple_chars():
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_slugify_ignore_list():
    assert slugify("a!b@c#", ignore=["!", "@", "#"]) == "a!b@c#"

def test_slugify_no_valid_chars_after_ignore():
    assert slugify("!!!", ignore="!") == "!!!"