import pytest
from unittest.mock import mock_open, patch
import json
from implementation import slugify, _load_transliteration_map


@pytest.fixture
def mock_transliteration_map():
    return {
        20320: "Ni ",
        22909: "Hao ",
        233: "e"
    }


@pytest.fixture
def mock_json_data(mock_transliteration_map):
    return json.dumps({str(k): v for k, v in mock_transliteration_map.items()})


def test_load_transliteration_map(mock_json_data):
    with patch("builtins.open", mock_open(read_data=mock_json_data)):
        result = _load_transliteration_map()
    assert result == {
        20320: "Ni ",
        22909: "Hao ",
        233: "e"
    }


def test_load_transliteration_map_missing_file():
    with patch("builtins.open", side_effect=FileNotFoundError):
        result = _load_transliteration_map()
    assert result == {}


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty_string():
    assert slugify("") is None


def test_slugify_punctuation_only():
    assert slugify("!@#$%") is None


def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"


def test_slugify_no_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"


def test_slugify_truncate_too_small():
    assert slugify("Call me maybe", truncate=1) is None


def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


def test_slugify_ignore_string():
    assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"


def test_slugify_mixed_chars():
    assert slugify("Résumé Café") == "resume-cafe"


def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_slugify_non_string_input():
    with pytest.raises(TypeError):
        slugify(123)


def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)


def test_slugify_unicode_transliteration(mock_json_data):
    with patch("builtins.open", mock_open(read_data=mock_json_data)):
        assert slugify("你好") == "ni-hao"


def test_slugify_preserved_chars():
    assert slugify("a@b#c", ignore="@#") == "a@b#c"


def test_slugify_complex_case():
    input_str = "  This is a TEST: 123, ABC!@#   "
    assert slugify(input_str, separator="_", lowercase=False) == "This_is_a_TEST_123_ABC"


def test_slugify_no_valid_chars_after_clean():
    assert slugify("???", ignore="") is None


def test_slugify_truncate_mid_word():
    assert slugify("hello world", truncate=8) == "hello"