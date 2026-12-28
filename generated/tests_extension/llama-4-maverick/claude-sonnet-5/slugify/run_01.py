import json
import os
import pytest
from implementation import slugify, _load_transliteration_map, _transliterate, _normalize_ignore_option

@pytest.fixture
def transliteration_map_path(tmp_path):
    data_path = tmp_path / 'slugify_data.json'
    transliteration_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(transliteration_map, f)
    return str(data_path)

@pytest.fixture
def mock_transliteration_map_file(monkeypatch, tmp_path):
    data_path = tmp_path / 'slugify_data.json'
    transliteration_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(transliteration_map, f)
    monkeypatch.setattr(os.path, 'dirname', lambda path: str(tmp_path))

def test_load_transliteration_map(transliteration_map_path, monkeypatch):
    monkeypatch.setattr(os.path, 'dirname', lambda path: os.path.dirname(transliteration_map_path))
    transliteration_map = _load_transliteration_map()
    assert transliteration_map == {20320: "Ni ", 22909: "Hao ", 233: "e"}

def test_load_transliteration_map_missing_file():
    assert _load_transliteration_map() == {}

def test_load_transliteration_map_invalid_json(tmp_path, monkeypatch):
    data_path = tmp_path / 'slugify_data.json'
    with open(data_path, 'w', encoding='utf-8') as f:
        f.write('Invalid JSON')
    monkeypatch.setattr(os.path, 'dirname', lambda path: str(tmp_path))
    assert _load_transliteration_map() == {}

def test_transliterate(mock_transliteration_map_file):
    assert _transliterate("你好é", set()) == "Ni Hao e"

def test_transliterate_ignore(mock_transliteration_map_file):
    assert _transliterate("你好é", {"你", "好"}) == "你好e"

def test_transliterate_ascii(mock_transliteration_map_file):
    assert _transliterate("Hello", set()) == "Hello"

def test_normalize_ignore_option_none():
    assert _normalize_ignore_option(None) == set()

def test_normalize_ignore_option_string():
    assert _normalize_ignore_option("abc") == set("abc")

def test_normalize_ignore_option_list():
    assert _normalize_ignore_option(["a", "b", "c"]) == set("abc")

def test_normalize_ignore_option_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore_option(123)

def test_normalize_ignore_option_invalid_item_type():
    with pytest.raises(TypeError):
        _normalize_ignore_option(["a", 123, "c"])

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
    assert slugify("!!!") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language_input(mock_transliteration_map_file):
    assert slugify("你好é") == "ni-hao-e"

def test_slugify_truncate_small_value():
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_truncate_type():
    with pytest.raises(ValueError):
        slugify("Hello", truncate="abc")

def test_slugify_invalid_truncate_value():
    with pytest.raises(ValueError):
        slugify("Hello", truncate=-1)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("Hello", ignore=123)