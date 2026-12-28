import pytest
from unittest.mock import patch, mock_open
from implementation import slugify, _load_transliteration_map, _normalize_ignore_option

@pytest.fixture
def mock_transliteration_map():
    return {
        20320: "Ni ",
        22909: "Hao ",
        233: "e"
    }

def test_load_transliteration_map(mock_transliteration_map):
    with patch('builtins.open', mock_open(read_data='{"20320": "Ni ", "22909": "Hao ", "233": "e"}')) as mock_file:
        result = _load_transliteration_map()
        assert result == mock_transliteration_map

def test_load_transliteration_map_file_not_found():
    with patch('builtins.open', side_effect=FileNotFoundError):
        with pytest.raises(FileNotFoundError):
            _load_transliteration_map()

def test_load_transliteration_map_invalid_json():
    with patch('builtins.open', mock_open(read_data='invalid json')):
        with pytest.raises(ValueError):
            _load_transliteration_map()

def test_normalize_ignore_option_none():
    assert _normalize_ignore_option(None) == set()

def test_normalize_ignore_option_str():
    assert _normalize_ignore_option("abc") == {'a', 'b', 'c'}

def test_normalize_ignore_option_list():
    assert _normalize_ignore_option(["a", "bc"]) == {'a', 'b', 'c'}

def test_normalize_ignore_option_tuple():
    assert _normalize_ignore_option(("a", "bc")) == {'a', 'b', 'c'}

def test_normalize_ignore_option_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore_option(123)

def test_normalize_ignore_option_invalid_list_item():
    with pytest.raises(TypeError):
        _normalize_ignore_option(["a", 123])

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_no_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language():
    assert slugify("你好") == "ni-hao"

def test_slugify_truncate_too_small():
    assert slugify("Call me maybe", truncate=1) is None

def test_slugify_invalid_string_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator_type():
    with pytest.raises(TypeError):
        slugify("Hello, World!", separator=123)

def test_slugify_invalid_truncate_type():
    with pytest.raises(TypeError):
        slugify("Hello, World!", truncate="ten")

def test_slugify_negative_truncate():
    with pytest.raises(ValueError):
        slugify("Hello, World!", truncate=-1)