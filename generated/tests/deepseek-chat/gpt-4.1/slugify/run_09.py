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

# Fixture to mock the file loading
@pytest.fixture
def mock_file(mock_transliteration_data):
    with patch('builtins.open', mock_open(read_data=json.dumps(mock_transliteration_data))):
        yield

class TestSlugifyBasic:
    def test_empty_string(self, mock_file):
        assert slugify("") is None

    def test_punctuation_only(self, mock_file):
        assert slugify("!@#$%^&*()") is None

    def test_basic_ascii(self, mock_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_mixed_case(self, mock_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_no_separator(self, mock_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator(self, mock_file):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_leading_trailing_whitespace(self, mock_file):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self, mock_file):
        assert slugify("foo---bar") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_no_break_words(self, mock_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self, mock_file):
        assert slugify("Hello World", truncate=1) is None

    def test_truncate_exact_length(self, mock_file):
        assert slugify("Hello World", truncate=10) == "hello-world"

    def test_truncate_middle_word(self, mock_file):
        assert slugify("Hello World", truncate=8) == "hello"

class TestSlugifyIgnore:
    def test_ignore_single_char(self, mock_file):
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_ignore_multiple_chars(self, mock_file):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_string(self, mock_file):
        assert slugify("Hello!World", ignore="!") == "hello!world"

    def test_ignore_list(self, mock_file):
        assert slugify("Hello!World", ignore=["!", "o"]) == "hello!worl-d"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_file):
        assert slugify("é") == "e"

    def test_chinese_transliteration(self, mock_file):
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignore(self, mock_file):
        assert slugify("é你好", ignore="é") == "e-ni-hao"

class TestSlugifyEdgeCases:
    def test_non_string_input(self, mock_file):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self, mock_file):
        with pytest.raises(ValueError):
            slugify("Hello", separator="")

    def test_invalid_truncate(self, mock_file):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=0)

    def test_invalid_ignore_type(self, mock_file):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)

    def test_all_ignored_chars(self, mock_file):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_chars_result_none(self, mock_file):
        assert slugify("!!!") is None