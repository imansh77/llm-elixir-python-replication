import json
import os
import pytest
from implementation import slugify

@pytest.fixture
def transliteration_map_path(tmp_path):
    data = {"65": "A", "66": "B"}
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w') as f:
        json.dump(data, f)
    original_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slugify_data.json')
    os.replace(file_path, original_path)
    yield
    if os.path.exists(original_path):
        os.remove(original_path)

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator='') == "madamimadam"

def test_slugify_lowercase():
    assert slugify('StUdLy CaPs', lowercase=False) == 'StUdLy-CaPs'

def test_slugify_truncate():
    assert slugify('Call me maybe', truncate=10) == 'call-me'

def test_slugify_ignore():
    assert slugify('你好，世界', ignore=['你', '好']) == '你好-shi-jie'

def test_slugify_empty_input():
    assert slugify('') is None

def test_slugify_punctuation_only_input():
    assert slugify('!!!') is None

def test_slugify_leading_trailing_whitespace():
    assert slugify('  foo   bar  ') == 'foo-bar'

def test_slugify_mixed_language_input():
    assert slugify('你好 world') == 'ni-hao-world'

def test_slugify_truncate_small_value():
    assert slugify('Call me maybe', truncate=1) is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator_type():
    with pytest.raises(TypeError):
        slugify('test', separator=123)

def test_slugify_invalid_lowercase_type():
    with pytest.raises(TypeError):
        slugify('test', lowercase='true')

def test_slugify_invalid_truncate_type():
    with pytest.raises(TypeError):
        slugify('test', truncate='10')

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify('test', ignore=123)

def test_slugify_invalid_ignore_list_item_type():
    with pytest.raises(TypeError):
        slugify('test', ignore=[123])

def test_transliteration_map_loaded(transliteration_map_path):
    assert slugify('AB') == 'a-b'

class TestSlugifyEdgeCases:
    def test_slugify_ignore_string(self):
        assert slugify('test', ignore='t') == 't-e-s-t'

    def test_slugify_ignore_list(self):
        assert slugify('test', ignore=['t', 's']) == 't-e-s-t'

    def test_slugify_truncate_zero(self):
        assert slugify('test', truncate=0) is None

    def test_slugify_truncate_negative(self):
        assert slugify('test', truncate=-1) is None