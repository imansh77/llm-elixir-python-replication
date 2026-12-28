# test_implementation.py
import json
import os
import pytest
from implementation import slugify, _load_transliteration_data, _normalize_ignore, _transliterate_char

@pytest.fixture
def transliteration_data():
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slugify_data.json')
    with open(data_path, encoding='utf-8') as f:
        return json.load(f)

def test_load_transliteration_data(transliteration_data):
    loaded_data = _load_transliteration_data()
    assert loaded_data == transliteration_data

def test_load_transliteration_data_file_not_found(monkeypatch):
    def mock_open(*args, **kwargs):
        raise FileNotFoundError
    monkeypatch.setattr('builtins.open', mock_open)
    assert _load_transliteration_data() == {}

def test_load_transliteration_data_invalid_json(monkeypatch):
    def mock_open(*args, **kwargs):
        class MockFile:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                pass
            def read(self):
                return 'Invalid JSON'
        return MockFile()
    monkeypatch.setattr('builtins.open', mock_open)
    assert _load_transliteration_data() == {}

def test_normalize_ignore_none():
    assert _normalize_ignore(None) == set()

def test_normalize_ignore_str():
    assert _normalize_ignore('abc') == {'a', 'b', 'c'}

def test_normalize_ignore_list():
    assert _normalize_ignore(['a', 'b', 'c']) == {'a', 'b', 'c'}

def test_normalize_ignore_list_with_duplicates():
    assert _normalize_ignore(['a', 'a', 'b']) == {'a', 'b'}

def test_normalize_ignore_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore(123)

def test_normalize_ignore_list_with_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore(['a', 123])

def test_transliterate_char_ignored():
    assert _transliterate_char('a', {'a'}) == 'a'

def test_transliterate_char_transliterated(transliteration_data):
    char = chr(int(next(iter(transliteration_data))))
    assert _transliterate_char(char, set()) == transliteration_data[str(ord(char))]

def test_transliterate_char_normalized():
    assert _transliterate_char('é', set()) == 'e'

def test_transliterate_char_unrepresentable():
    assert _transliterate_char('\u200b', set()) == ''

def test_slugify_type_error():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_truncate_negative():
    with pytest.raises(ValueError):
        slugify('test', truncate=-1)

def test_slugify_ignore_invalid_type():
    with pytest.raises(TypeError):
        slugify('test', ignore=123)

def test_slugify_ignore_list_with_invalid_type():
    with pytest.raises(TypeError):
        slugify('test', ignore=['a', 123])

def test_slugify_empty_string():
    assert slugify('') is None

def test_slugify_punctuation_only():
    assert slugify('!@#$') is None

def test_slugify_simple():
    assert slugify('Hello, World!') == 'hello-world'

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator='') == 'madamimadam'

def test_slugify_lowercase():
    assert slugify('StUdLy CaPs', lowercase=False) == 'StUdLy-CaPs'

def test_slugify_truncate():
    assert slugify('Call me maybe', truncate=10) == 'call-me'

def test_slugify_ignore():
    assert slugify('你好，世界', ignore=['你', '好']) == '你好-shi-jie'

def test_slugify_whitespace_cleanup():
    assert slugify('  foo   bar  ') == 'foo-bar'

def test_slugify_mixed_language():
    assert slugify('你好 world') == 'ni-hao-world'

def test_slugify_truncate_edge_case():
    assert slugify('a b c', truncate=1) is None

def test_slugify_ignore_pattern():
    assert slugify('a,b,c', ignore=',') == 'a,b,c'