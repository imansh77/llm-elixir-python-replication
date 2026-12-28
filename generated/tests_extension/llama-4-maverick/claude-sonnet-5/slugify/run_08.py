import json
import os
import pytest
from implementation import slugify, _load_transliteration_data, _transliterate, _normalize_ignore_option

@pytest.fixture
def transliteration_data_file(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    original_cwd = os.getcwd()
    os.chdir(tmp_path)
    try:
        yield
    finally:
        os.chdir(original_cwd)

def test_load_transliteration_data(transliteration_data_file):
    data = _load_transliteration_data()
    assert data == {"20320": "Ni ", "22909": "Hao ", "233": "e"}

def test_load_transliteration_data_file_not_found():
    data = _load_transliteration_data()
    assert data == {}

def test_transliterate(transliteration_data_file):
    text = "你好é"
    ignore_set = set()
    result = _transliterate(text, ignore_set)
    assert result == "Ni Hao e"

def test_transliterate_with_ignore(transliteration_data_file):
    text = "你好é"
    ignore_set = {"你", "é"}
    result = _transliterate(text, ignore_set)
    assert result == "你Hao é"

def test_normalize_ignore_option_none():
    result = _normalize_ignore_option(None)
    assert result == set()

def test_normalize_ignore_option_str():
    result = _normalize_ignore_option("abc")
    assert result == {"a", "b", "c"}

def test_normalize_ignore_option_list():
    result = _normalize_ignore_option(["a", "bc"])
    assert result == {"a", "b", "c"}

def test_normalize_ignore_option_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore_option(123)

def test_slugify_basic():
    result = slugify("Hello, World!")
    assert result == "hello-world"

def test_slugify_separator():
    result = slugify("Madam, I'm Adam", separator="")
    assert result == "madamimadam"

def test_slugify_lowercase_false():
    result = slugify("StUdLy CaPs", lowercase=False)
    assert result == "StUdLy-CaPs"

def test_slugify_truncate():
    result = slugify("Call me maybe", truncate=10)
    assert result == "call-me"

def test_slugify_ignore(transliteration_data_file):
    result = slugify("你好，世界", ignore=["你", "好"])
    assert result == "你好-shi-jie"

def test_slugify_empty_input():
    result = slugify("")
    assert result is None

def test_slugify_punctuation_only_input():
    result = slugify("!!!")
    assert result is None

def test_slugify_leading_trailing_whitespace():
    result = slugify("  foo   bar  ")
    assert result == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data_file):
    result = slugify("你好 World")
    assert result == "ni-hao-world"

def test_slugify_truncate_small_value():
    result = slugify("Call me maybe", truncate=2)
    assert result is None

def test_slugify_invalid_string_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator_type():
    with pytest.raises(TypeError):
        slugify("test", separator=123)

def test_slugify_invalid_lowercase_type():
    with pytest.raises(TypeError):
        slugify("test", lowercase=123)

def test_slugify_invalid_truncate_type():
    with pytest.raises(TypeError):
        slugify("test", truncate="123")

def test_slugify_negative_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)