import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_translit_data():
    return {
        "20320": "Ni ",  # 你
        "22909": "Hao ",  # 好
        "233": "e",      # é
        "246": "oe",     # ö
    }

# Test cases
class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_simple_ascii(self):
        assert slugify("Hello World") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_leading_trailing_spaces(self):
        assert slugify("  foo  bar  ") == "foo-bar"

    def test_multiple_spaces(self):
        assert slugify("foo    bar") == "foo-bar"

    def test_unicode_transliteration(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_translit_data)
            assert slugify("你好") == "ni-hao"

    def test_ignored_chars(self):
        assert slugify("hello!world", ignore="!") == "hello!world"

    def test_ignored_chars_list(self):
        assert slugify("hello!world?", ignore=["!", "?"]) == "hello!world?"

    def test_truncate_mid_word(self):
        assert slugify("hello world", truncate=8) == "hello"

    def test_truncate_at_separator(self):
        assert slugify("hello world", truncate=6) == "hello"

    def test_truncate_smaller_than_first_word(self):
        assert slugify("hello world", truncate=3) == "hel"

    def test_truncate_no_valid_words(self):
        assert slugify("hello world", truncate=1) == "h"

    def test_no_translit_file(self):
        with patch("builtins.open", side_effect=FileNotFoundError()):
            assert slugify("hello world") == "hello-world"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_ignored_chars_with_spaces(self):
        assert slugify("a ! b", ignore="!") == "a-!-b"

    def test_transliterated_ignored_chars(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_translit_data)
            assert slugify("你好", ignore="你") == "你-hao"

    def test_mixed_ignored_and_translit(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_translit_data)
            assert slugify("é你好", ignore="好") == "e-ni-好"

    def test_complex_truncation(self):
        assert slugify("this is a long string", truncate=10) == "this-is-a"

    def test_truncate_exact_length(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_umlaut_transliteration(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_translit_data)
            assert slugify("föö") == "foeoe"

    def test_combined_unicode_chars(self, mock_translit_data):
        with patch("builtins.open", mock_open()) as mock_file:
            mock_file.return_value.__enter__.return_value.read.return_value = json.dumps(mock_translit_data)
            assert slugify("é你好ö") == "e-ni-haooe"