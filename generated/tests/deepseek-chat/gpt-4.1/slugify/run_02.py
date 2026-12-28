import pytest
from unittest.mock import patch, mock_open
import json
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u"
    }

# Fixture for mock file content
@pytest.fixture
def mock_file_content(mock_transliteration_data):
    return json.dumps(mock_transliteration_data)

# Test cases
class TestSlugify:
    def test_basic_conversion(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_mixed_language(self, mock_transliteration_data, mock_file_content):
        with patch("builtins.open", mock_open(read_data=mock_file_content)):
            assert slugify("你好") == "ni-hao"

    def test_unicode_normalization(self, mock_transliteration_data, mock_file_content):
        with patch("builtins.open", mock_open(read_data=mock_file_content)):
            assert slugify("é") == "e"

    def test_repeated_separators(self):
        assert slugify("foo---bar") == "foo-bar"

    def test_leading_trailing_separators(self):
        assert slugify("-foo-bar-") == "foo-bar"

    def test_small_truncate(self):
        assert slugify("hello world", truncate=1) is None

    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("test", separator="")

    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=0)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)

    def test_transliteration_with_ignored_chars(self, mock_transliteration_data, mock_file_content):
        with patch("builtins.open", mock_open(read_data=mock_file_content)):
            assert slugify("ü", ignore=["ü"]) == "ü"

    def test_no_transliteration_file(self):
        with patch("builtins.open", side_effect=FileNotFoundError):
            with pytest.raises(RuntimeError):
                slugify("test")

    def test_invalid_transliteration_file(self):
        with patch("builtins.open", mock_open(read_data="invalid json")):
            with pytest.raises(RuntimeError):
                slugify("test")

    def test_complex_case(self, mock_transliteration_data, mock_file_content):
        with patch("builtins.open", mock_open(read_data=mock_file_content)):
            result = slugify(
                "  This is a TEST: 你好世界!  ",
                separator="_",
                lowercase=False,
                truncate=20,
                ignore=["!"]
            )
            assert result == "This_is_a_TEST_Ni_Hao_shijie!"