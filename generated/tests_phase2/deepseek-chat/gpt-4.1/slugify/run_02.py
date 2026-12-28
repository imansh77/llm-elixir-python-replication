import json
import os
import pytest
from implementation import slugify

# Fixture to create a temporary slugify_data.json file
@pytest.fixture
def translit_map_file(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(file_path)

def test_basic_slugify(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("Hello, World!") == "hello-world"

def test_empty_separator(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_preserve_case(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_truncate(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_ignore_chars(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_empty_input(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("") is None

def test_punctuation_only(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("!@#$%^&*()") is None

def test_whitespace_handling(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("  foo   bar  ") == "foo-bar"

def test_mixed_language(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("你好Hello") == "ni-haohello"

def test_custom_separator(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("a b c", separator="_") == "a_b_c"

def test_truncate_too_small(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("hello world", truncate=1) is None

def test_ignore_list(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

def test_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")

def test_invalid_truncate_value(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    with pytest.raises(ValueError):
        slugify("test", truncate=0)

def test_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

def test_transliteration_map_not_found(tmp_path):
    os.chdir(tmp_path)
    with pytest.raises(RuntimeError):
        slugify("test")

def test_transliteration_map_invalid_json(tmp_path):
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("invalid json")
    os.chdir(tmp_path)
    with pytest.raises(RuntimeError):
        slugify("test")

def test_leading_trailing_separators(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("-test-", separator="-") == "test"

def test_repeated_separators(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("a--b---c", separator="-") == "a-b-c"

def test_non_ascii_alnum(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("café") == "cafe"

def test_unicode_normalization(translit_map_file):
    os.chdir(os.path.dirname(translit_map_file))
    assert slugify("café") == slugify("cafe\u0301")