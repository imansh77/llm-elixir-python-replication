import pytest
from implementation import slugify
from unittest.mock import patch, mock_open

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic_ascii():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("leading and trailing  ", separator="_") == "leading_and_trailing"

def test_slugify_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("a b c d e", truncate=3) == "a-b"
    assert slugify("verylongword", truncate=5) == "veryl"
    assert slugify("a b c", truncate=1) is None

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("$100 + $200", ignore=["$", "+"]) == "$100+$200"
    assert slugify("test@example.com", ignore=["@"]) == "test@example-com"

def test_slugify_separator_options():
    assert slugify("hello world", separator="_") == "hello_world"
    assert slugify("hello world", separator="") == "helloworld"
    assert slugify("hello  world", separator="+") == "hello+world"

def test_slugify_case_handling():
    assert slugify("UpperCase", lowercase=False) == "UpperCase"
    assert slugify("UpperCase", lowercase=True) == "uppercase"

def test_slugify_unicode_transliteration(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=mock_transliteration_data):
            assert slugify("你好") == "ni-hao"
            assert slugify("é") == "e"

def test_slugify_mixed_languages(mock_transliteration_data):
    with patch("builtins.open", mock_open()) as mock_file:
        with patch("json.load", return_value=mock_transliteration_data):
            assert slugify("Hello 你好") == "hello-ni-hao"
            assert slugify("é你好é") == "e-ni-hao-e"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)  # type: ignore
    with pytest.raises(TypeError):
        slugify(None)  # type: ignore

def test_slugify_edge_cases():
    assert slugify("a") == "a"
    assert slugify("a b c", truncate=5) == "a-b-c"
    assert slugify("a!b!c", ignore="!") == "a!b!c"
    assert slugify("---a---b---c---") == "a-b-c"