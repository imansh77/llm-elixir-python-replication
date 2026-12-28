import pytest
from unittest.mock import mock_open, patch
from implementation import slugify, _load_transliteration_data, _transliterate


@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }


def test_load_transliteration_data(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        result = _load_transliteration_data()
    assert result == mock_transliteration_data


def test_load_transliteration_data_file_not_found():
    with patch("builtins.open", side_effect=FileNotFoundError):
        result = _load_transliteration_data()
    assert result == {}


def test_load_transliteration_data_json_decode_error():
    with patch("builtins.open", mock_open(read_data="invalid json")):
        result = _load_transliteration_data()
    assert result == {}


def test_transliterate_with_lookup(mock_transliteration_data):
    assert _transliterate("你", mock_transliteration_data) == "Ni "


def test_transliterate_without_lookup():
    assert _transliterate("é", {}) == "e"


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty_string():
    assert slugify("") is None


def test_slugify_punctuation_only():
    assert slugify("!!!") is None


def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"


def test_slugify_no_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"


def test_slugify_truncate_too_short():
    assert slugify("Call me maybe", truncate=1) is None


def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


def test_slugify_ignore_string():
    assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"


def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_slugify_mixed_language(mock_transliteration_data):
    with patch("implementation._load_transliteration_data", return_value=mock_transliteration_data):
        assert slugify("你好") == "ni-hao"


def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)  # type: ignore


def test_slugify_no_valid_chars_after_cleanup():
    assert slugify("???") is None


def test_slugify_empty_after_truncate():
    assert slugify("a b c", truncate=1) is None


def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"


def test_slugify_complex_case():
    assert slugify("Mëtàl Hëàd: 2", separator="_", lowercase=False) == "Metal_Head_2"