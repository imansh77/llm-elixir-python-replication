import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

@pytest.fixture
def mock_transliteration_data():
    return {
        20320: "Ni ",
        22909: "Hao ",
        233: "e"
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

def test_slugify_non_ascii():
    with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data()):
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"
        assert slugify("é") == "e"
        assert slugify("你好") == "ni-hao"

def test_slugify_with_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"
    assert slugify("Hello World", separator="") == "helloworld"

def test_slugify_empty_after_processing():
    assert slugify("...") is None
    assert slugify("--") is None

def test_slugify_truncate_too_small():
    assert slugify("Hello World", truncate=1) is None
    assert slugify("Hello World", truncate=2) == "he"

def test_slugify_preserves_ignored_chars():
    assert slugify("Hello! World?", ignore="!?") == "hello!-world?"
    assert slugify("Test@test", ignore="@") == "test@test"

def test_slugify_combining_diacritics():
    assert slugify("café") == "cafe"
    assert slugify("résumé") == "resume"

def test_slugify_repeated_separators():
    assert slugify("Hello---World") == "hello-world"
    assert slugify("Hello   World") == "hello-world"