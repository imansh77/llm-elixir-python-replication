import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_with_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"

def test_slugify_with_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello! World?", ignore="!") == "hello!-world"

def test_slugify_edge_cases():
    assert slugify("") is None
    assert slugify("  ") is None
    assert slugify("!@#$%") is None
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language():
    with patch("builtins.open", mock_open(read_data='{"20320": "Ni ", "22909": "Hao "}')):
        assert slugify("你好") == "ni-hao"

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"
    assert slugify("Hello World", separator="") == "helloworld"

def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

def test_slugify_very_small_truncate():
    assert slugify("Hello World", truncate=1) == ""
    assert slugify("Hello World", truncate=2) == ""

def test_slugify_ignore_multiple_chars():
    assert slugify("Hello! World?", ignore=["!", "?"]) == "hello!-world?"
    assert slugify("a*b*c", ignore="*") == "a*b*c"

def test_slugify_repeated_separators():
    assert slugify("Hello   World") == "hello-world"
    assert slugify("Hello---World", separator="-") == "hello-world"