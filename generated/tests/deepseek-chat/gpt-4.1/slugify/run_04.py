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
        "252": "u",
    }

# Test basic slugification
def test_basic_slugification():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

# Test empty and invalid inputs
def test_empty_and_invalid_inputs():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None
    with pytest.raises(TypeError):
        slugify(123)
    with pytest.raises(ValueError):
        slugify("test", separator="")

# Test whitespace handling
def test_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("multiple    spaces") == "multiple-spaces"

# Test truncation
def test_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("a b c d", truncate=1) == "a"
    assert slugify("a b c d", truncate=0) is None

# Test ignore parameter
def test_ignore_parameter():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("résumé", ignore=["é"]) == "résumé"
    assert slugify("Mötley Crüe", ignore=["ö", "ü"]) == "mötley-crüe"

# Test unicode transliteration
def test_unicode_transliteration(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=mock_transliteration_data):
            assert slugify("你好") == "ni-hao"
            assert slugify("é") == "e"
            assert slugify("ü") == "u"

# Test mixed language input
def test_mixed_language_input(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=mock_transliteration_data):
            assert slugify("Hello 你好") == "hello-ni-hao"
            assert slugify("é Hello ü") == "e-hello-u"

# Test custom separator
def test_custom_separator():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"
    assert slugify("hello world", separator="++") == "hello++world"

# Test case preservation
def test_case_preservation():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

# Test edge cases with truncation
def test_edge_cases_with_truncation():
    assert slugify("a b c d", truncate=1) == "a"
    assert slugify("a b c d", truncate=2) == "a"
    assert slugify("a b c d", truncate=3) == "a-b"
    assert slugify("a", truncate=0) is None

# Test ignore list vs string
def test_ignore_list_vs_string():
    assert slugify("a!b@c", ignore=["!", "@"]) == "a!b@c"
    assert slugify("a!b@c", ignore="!@") == "a!b@c"