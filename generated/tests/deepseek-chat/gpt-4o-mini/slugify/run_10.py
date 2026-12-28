import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

# Test cases
class TestSlugify:
    def test_basic_ascii_conversion(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("Hello, World!") == "hello-world"

    def test_empty_separator(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_chars(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_empty_input(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("") is None

    def test_punctuation_only(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("!@#$%") is None

    def test_whitespace_handling(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("  foo   bar  ") == "foo-bar"

    def test_unicode_transliteration(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("é") == "e"

    def test_custom_separator(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("a b c", separator="_") == "a_b_c"

    def test_truncate_too_small(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("hello world", truncate=1) == ""

    def test_mixed_language_input(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("你好hello") == "ni-haohello"

    def test_ignore_multiple_chars(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

    def test_no_valid_chars_after_processing(self, mock_transliteration_data):
        with patch('implementation.load_transliteration_data', return_value=mock_transliteration_data):
            assert slugify("???", ignore=[]) is None

    def test_file_not_found(self):
        with patch('builtins.open', side_effect=FileNotFoundError):
            with pytest.raises(FileNotFoundError):
                slugify("test")