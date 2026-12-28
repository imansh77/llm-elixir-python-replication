import pytest
from unittest.mock import mock_open, patch
from implementation import slugify, _load_transliteration_data

@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_load_transliteration_data(mock_transliteration_data):
    test_data = json.dumps(mock_transliteration_data)
    with patch("builtins.open", mock_open(read_data=test_data)):
        result = _load_transliteration_data()
    assert result == mock_transliteration_data

def test_load_transliteration_data_file_not_found():
    with patch("pathlib.Path.exists", return_value=False):
        result = _load_transliteration_data()
    assert result == {}

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_only_punctuation():
    assert slugify("!@#$%^") is None

def test_slugify_lowercase_disabled():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_custom_separator():
    assert slugify("hello world", separator="_") == "hello_world"

def test_slugify_no_separator():
    assert slugify("hello world", separator="") == "helloworld"

def test_slugify_multiple_spaces():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_truncation_too_short():
    assert slugify("hello world", truncate=2) == "he"

def test_slugify_with_ignored_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_str_arg():
    assert slugify("hello*world", ignore="*") == "hello*world"

def test_slugify_with_transliteration():
    with patch.dict("implementation._TRANSLITERATION_MAP", {"20320": "Ni"}):
        assert slugify("你好") == "ni-hao"

def test_slugify_with_normalization():
    # é in decomposed form (e + combining acute accent)
    decomposed = "e\u0301"
    assert slugify(decomposed) == "e"

def test_slugify_returns_none_if_no_alphanum():
    assert slugify("--..--") is None

def test_slugify_truncate_removes_trailing_separator():
    assert slugify("hello world", truncate=7) == "hello"