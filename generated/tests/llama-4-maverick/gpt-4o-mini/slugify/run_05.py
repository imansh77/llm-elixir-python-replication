# test_implementation.py
import json
import pytest
from unittest.mock import patch, mock_open
from implementation import slugify, load_transliteration_data

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_load_transliteration_data(transliteration_data):
    mock_file = mock_open(read_data=json.dumps(transliteration_data))
    with patch('builtins.open', mock_file):
        data = load_transliteration_data('slugify_data.json')
        assert data == transliteration_data

class TestSlugify:
    @patch('implementation.load_transliteration_data')
    def test_default_slugify(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Hello, World!") == "hello-world"

    @patch('implementation.load_transliteration_data')
    def test_custom_separator(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    @patch('implementation.load_transliteration_data')
    def test_lowercase_false(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    @patch('implementation.load_transliteration_data')
    def test_truncate(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Call me maybe", truncate=10) == "call-me"

    @patch('implementation.load_transliteration_data')
    def test_ignore_characters(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    @patch('implementation.load_transliteration_data')
    def test_empty_input(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("") is None

    @patch('implementation.load_transliteration_data')
    def test_punctuation_only_input(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("!@#$") is None

    @patch('implementation.load_transliteration_data')
    def test_leading_trailing_whitespace(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("  foo   bar  ") == "foo-bar"

    @patch('implementation.load_transliteration_data')
    def test_repeated_whitespace(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("foo   bar") == "foo-bar"

    @patch('implementation.load_transliteration_data')
    def test_mixed_language_input(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("你好 world") == "ni-hao-world"

    @patch('implementation.load_transliteration_data')
    def test_small_truncate_value(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Call me maybe", truncate=2) == "call"

    @patch('implementation.load_transliteration_data')
    def test_unicode_transliteration(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("école") == "ecole"

    @patch('implementation.load_transliteration_data')
    def test_ignore_list(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

    @patch('implementation.load_transliteration_data')
    def test_ignore_string(self, mock_load_transliteration_data, transliteration_data):
        mock_load_transliteration_data.return_value = transliteration_data
        assert slugify("Hello, World!", ignore="HW") == "Hello-World"