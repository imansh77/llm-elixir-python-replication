import pytest
from implementation import slugify
from unittest.mock import patch, mock_open
import json

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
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
        slugify(123)  # type: ignore

# Test separator options
def test_separator_options():
    assert slugify("a b c", separator="_") == "a_b_c"
    assert slugify("a b c", separator="") == "abc"
    with pytest.raises(ValueError):
        slugify("test", separator="")

# Test lowercase option
def test_lowercase_option():
    assert slugify("UpperCase", lowercase=True) == "uppercase"
    assert slugify("UpperCase", lowercase=False) == "UpperCase"

# Test truncate option
def test_truncate_option():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("a b c d e", truncate=3) == "a"
    assert slugify("a b c d e", truncate=1) is None

# Test ignore option
def test_ignore_option():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("a!b@c#", ignore=["@"]) == "ab@c"
    assert slugify("a!b@c#", ignore=["!", "@", "#"]) == "a!b@c#"

# Test unicode handling with mock transliteration data
def test_unicode_handling(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        mock_file.return_value.read.return_value = json.dumps(mock_transliteration_data)
        assert slugify("é") == "e"
        assert slugify("你好") == "ni-hao"

# Test whitespace handling
def test_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify(" leading and trailing ") == "leading-and-trailing"

# Test separator cleanup
def test_separator_cleanup():
    assert slugify("a--b---c", separator="-") == "a-b-c"
    assert slugify("-a-b-c-", separator="-") == "a-b-c"

# Test invalid truncate values
def test_invalid_truncate_values():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="invalid")  # type: ignore

# Test ignore parameter types
def test_ignore_parameter_types():
    assert slugify("a!b@c#", ignore="@") == "ab@c"
    assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"
    with pytest.raises(TypeError):
        slugify("test", ignore=123)  # type: ignore

# Test mixed language input
def test_mixed_language_input(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        mock_file.return_value.read.return_value = json.dumps(mock_transliteration_data)
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("é Hello 你好") == "e-hello-ni-hao"

# Test all punctuation removed when not ignored
def test_punctuation_removal():
    assert slugify("a!b@c#") == "abc"
    assert slugify("a.b.c") == "a-b-c"

# Test edge cases with truncate
def test_edge_cases_with_truncate():
    assert slugify("a b c", truncate=1) == "a"
    assert slugify("a b c", truncate=2) == "a"
    assert slugify("a b c", truncate=3) == "a"
    assert slugify("a b c", truncate=4) == "a-b"