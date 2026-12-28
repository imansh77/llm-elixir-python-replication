# test_implementation.py
import json
import os
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data_file(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    data_file = tmp_path / 'slugify_data.json'
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    original_cwd = os.getcwd()
    os.chdir(tmp_path)
    try:
        yield
    finally:
        os.chdir(original_cwd)

def test_slugify_default(transliteration_data_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(transliteration_data_file):
    assert slugify("Madam, I'm Adam", separator='') == "madamimadam"

def test_slugify_lowercase(transliteration_data_file):
    assert slugify('StUdLy CaPs', lowercase=False) == 'StUdLy-CaPs'

def test_slugify_truncate(transliteration_data_file):
    assert slugify('Call me maybe', truncate=10) == 'call-me'

def test_slugify_ignore(transliteration_data_file):
    assert slugify('你好，世界', ignore=['你', '好']) == '你好-shi-jie'

def test_slugify_empty_input(transliteration_data_file):
    assert slugify('') is None

def test_slugify_punctuation_only_input(transliteration_data_file):
    assert slugify('!@#$') is None

def test_slugify_leading_trailing_whitespace(transliteration_data_file):
    assert slugify('  foo   bar  ') == 'foo-bar'

def test_slugify_repeated_whitespace(transliteration_data_file):
    assert slugify('foo   bar') == 'foo-bar'

def test_slugify_mixed_language_input(transliteration_data_file):
    assert slugify('你好 world') == 'ni-hao-world'

def test_slugify_small_truncate_value(transliteration_data_file):
    assert slugify('Call me maybe', truncate=1) is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator_type(transliteration_data_file):
    with pytest.raises(TypeError):
        slugify('test', separator=123)

def test_slugify_invalid_truncate_type(transliteration_data_file):
    with pytest.raises(TypeError):
        slugify('test', truncate='abc')

def test_slugify_negative_truncate(transliteration_data_file):
    with pytest.raises(ValueError):
        slugify('test', truncate=-1)

def test_slugify_ignore_invalid_type(transliteration_data_file):
    with pytest.raises(TypeError):
        slugify('test', ignore=123)

def test_slugify_ignore_list_with_invalid_type(transliteration_data_file):
    with pytest.raises(TypeError):
        slugify('test', ignore=[1, 2, 3])

def test_transliteration_data_file_not_found(tmp_path):
    original_cwd = os.getcwd()
    os.chdir(tmp_path)
    try:
        with pytest.raises(FileNotFoundError):
            slugify('test')
    finally:
        os.chdir(original_cwd)

def test_transliteration_data_file_invalid_json(tmp_path):
    data_file = tmp_path / 'slugify_data.json'
    with open(data_file, 'w', encoding='utf-8') as f:
        f.write('Invalid JSON')
    original_cwd = os.getcwd()
    os.chdir(tmp_path)
    try:
        with pytest.raises(ValueError):
            slugify('test')
    finally:
        os.chdir(original_cwd)