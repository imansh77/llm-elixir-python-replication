import pytest
from implementation import slugify
from unittest.mock import patch

@pytest.fixture
def mock_transliteration_map():
    return {
        "20320": "Ni ",  # Unicode for 你
        "22909": "Hao ",  # Unicode for 好
        "233": "e",  # Unicode for é
    }

def test_slugify_basic_conversion():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("...!@#") is None

def test_slugify_with_separator():
    assert slugify("foo bar baz", separator="+") == "foo+bar+baz"
    assert slugify("hello world", separator="_") == "hello_world"

def test_slugify_with_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("one two three", truncate=5) == "one"
    assert slugify("short", truncate=2) is None

def test_slugify_with_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("keep-dashes", ignore="-") == "keep-dashes"
    assert slugify("special$char", ignore="$") == "special$char"

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("multiple\nlines") == "multiple-lines"
    assert slugify("\ttabs\t\ttoo\t") == "tabs-too"

def test_slugify_unicode_transliteration(mock_transliteration_map):
    with patch.dict("implementation._TRANSLITERATION_MAP", mock_transliteration_map):
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"
        assert slugify("éclair") == "eclair"

def test_slugify_mixed_languages(mock_transliteration_map):
    with patch.dict("implementation._TRANSLITERATION_MAP", mock_transliteration_map):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Crème brûlée") == "creme-brulee"

def test_slugify_case_preservation():
    assert slugify("UpperCase", lowercase=False) == "UpperCase"
    assert slugify("LowerCase", lowercase=True) == "lowercase"

def test_slugify_preserve_numbers():
    assert slugify("version 2.0") == "version-20"
    assert slugify("100% real") == "100-real"
    assert slugify("99 bottles", ignore=".") == "99-bottles"

def test_slugify_combined_options():
    assert slugify("This is a Test", separator="+", lowercase=False, truncate=10) == "This+is+a"
    assert slugify("Preserve $ignored", ignore="$", truncate=12) == "preserve-$ignored"