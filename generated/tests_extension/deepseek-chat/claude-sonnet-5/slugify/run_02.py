import pytest
from unittest.mock import mock_open, patch
from implementation import slugify, _load_transliteration_map, _normalize_ignore, _transliterate_char


@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }


def test_load_transliteration_map(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        result = _load_transliteration_map()
    assert result == mock_transliteration_data


def test_load_transliteration_map_file_not_found():
    with patch('builtins.open', side_effect=FileNotFoundError):
        result = _load_transliteration_map()
    assert result == {}


def test_load_transliteration_map_json_decode_error():
    with patch('builtins.open', mock_open(read_data='invalid json')):
        with patch('json.load', side_effect=json.JSONDecodeError('', '', 0)):
            result = _load_transliteration_map()
    assert result == {}


def test_normalize_ignore_none():
    assert _normalize_ignore(None) == set()


def test_normalize_ignore_string():
    assert _normalize_ignore("abc") == {"a", "b", "c"}


def test_normalize_ignore_list():
    assert _normalize_ignore(["a", "bc"]) == {"a", "b", "c"}


def test_normalize_ignore_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore(123)


def test_transliterate_char_with_mapping(mock_transliteration_data):
    char = chr(20320)  # 你
    assert _transliterate_char(char, mock_transliteration_data) == "Ni "


def test_transliterate_char_ascii():
    assert _transliterate_char("a", {}) == "a"


def test_transliterate_char_non_ascii_no_mapping():
    char = chr(1234)  # Ӓ
    assert _transliterate_char(char, {}) == ""


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"


def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"


def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


def test_slugify_empty_input():
    assert slugify("") is None


def test_slugify_punctuation_only():
    assert slugify("!@#$%") is None


def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_slugify_truncate_too_small():
    assert slugify("hello world", truncate=1) is None


def test_slugify_invalid_string_type():
    with pytest.raises(TypeError):
        slugify(123)


def test_slugify_negative_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)


def test_slugify_mixed_language():
    with patch('implementation._load_transliteration_map', return_value={"20320": "Ni ", "22909": "Hao "}):
        assert slugify("你好") == "ni-hao"


def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"


def test_slugify_repeated_separators():
    assert slugify("foo---bar") == "foo-bar"


def test_slugify_all_ignored_chars():
    assert slugify("你好", ignore=["你", "好"]) == "你好"