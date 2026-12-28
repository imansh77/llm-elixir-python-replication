import pytest
from unittest.mock import mock_open, patch
from implementation import slugify, _load_transliteration_data, _normalize_ignore, _transliterate_char


@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }


def test_load_transliteration_data_success(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        result = _load_transliteration_data()
    assert result == mock_transliteration_data


def test_load_transliteration_data_file_not_found():
    with patch("builtins.open", side_effect=FileNotFoundError):
        result = _load_transliteration_data()
    assert result == {}


def test_load_transliteration_data_json_decode_error():
    with patch("builtins.open", mock_open(read_data="invalid json")):
        with patch("json.load", side_effect=json.JSONDecodeError("", "", 0)):
            result = _load_transliteration_data()
    assert result == {}


def test_normalize_ignore_none():
    assert _normalize_ignore(None) == set()


def test_normalize_ignore_string():
    assert _normalize_ignore("abc") == {"a", "b", "c"}


def test_normalize_ignore_list():
    assert _normalize_ignore(["a", "bc"]) == {"a", "b", "c"}


def test_normalize_ignore_invalid_type():
    with pytest.raises(TypeError):
        _normalize_ignore(123)  # type: ignore


def test_transliterate_char_ignored():
    assert _transliterate_char("a", {"a"}) == "a"


def test_transliterate_char_in_map(mock_transliteration_data):
    with patch.dict("implementation._TRANSLITERATION_MAP", mock_transliteration_data):
        assert _transliterate_char("你", set()) == "Ni "


def test_transliterate_char_not_in_map():
    assert _transliterate_char("é", set()) == "e"


def test_transliterate_char_untransliteratable():
    assert _transliterate_char("☺", set()) == ""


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


def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_slugify_truncate_too_small():
    assert slugify("hello world", truncate=1) is None


def test_slugify_mixed_language():
    with patch.dict("implementation._TRANSLITERATION_MAP", {"20320": "Ni ", "22909": "Hao "}):
        assert slugify("你好世界") == "ni-hao-shi-jie"


def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)  # type: ignore


def test_slugify_negative_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)


def test_slugify_ignore_non_string_list_items():
    with pytest.raises(TypeError):
        slugify("test", ignore=["a", 123])  # type: ignore


def test_slugify_ignore_non_string_or_list():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)  # type: ignore


def test_slugify_no_transliteration_needed():
    assert slugify("this-is-a-test") == "this-is-a-test"


def test_slugify_all_ignored_chars():
    assert slugify("♥♥♥", ignore="♥") == "♥♥♥"


def test_slugify_complex_truncation():
    assert slugify("this is a longer string", truncate=10) == "this-is-a"