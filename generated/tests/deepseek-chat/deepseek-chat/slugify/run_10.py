import pytest
from implementation import slugify
from unittest.mock import patch, mock_open
import json

# Sample transliteration data for testing
TEST_TRANSLIT_DATA = {
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e"
}

@pytest.fixture
def mock_translit_file():
    json_data = json.dumps(TEST_TRANSLIT_DATA)
    with patch("builtins.open", mock_open(read_data=json_data)):
        yield

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^") is None

    def test_simple_ascii(self, mock_translit_file):
        assert slugify("Hello World") == "hello-world"

    def test_lowercase_disabled(self, mock_translit_file):
        assert slugify("UpperCase", lowercase=False) == "UpperCase"

    def test_custom_separator(self, mock_translit_file):
        assert slugify("a b c", separator="_") == "a_b_c"

    def test_empty_separator(self, mock_translit_file):
        assert slugify("a b c", separator="") == "abc"

class TestSlugifyTruncation:
    def test_truncate_longer_than_result(self, mock_translit_file):
        assert slugify("a b c", truncate=10) == "a-b-c"

    def test_truncate_to_word_boundary(self, mock_translit_file):
        assert slugify("alpha beta gamma", truncate=8) == "alpha-beta"

    def test_truncate_too_small(self, mock_translit_file):
        assert slugify("a b c", truncate=1) == ""

    def test_truncate_exact_length(self, mock_translit_file):
        assert slugify("abc def", truncate=7) == "abc-def"

class TestSlugifyIgnoredChars:
    def test_ignore_single_char(self, mock_translit_file):
        assert slugify("a@b#c", ignore="@") == "a@b-c"

    def test_ignore_multiple_chars(self, mock_translit_file):
        assert slugify("a@b#c", ignore=["@", "#"]) == "a@b#c"

    def test_ignore_unicode_chars(self, mock_translit_file):
        assert slugify("你好abc", ignore="你") == "你abc"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_translit_file):
        assert slugify("é") == "e"

    def test_unicode_ignored(self, mock_translit_file):
        assert slugify("é", ignore="é") == "é"

    def test_mixed_unicode_transliteration(self, mock_translit_file):
        assert slugify("你好") == "ni-hao"

class TestSlugifyEdgeCases:
    def test_multiple_spaces(self, mock_translit_file):
        assert slugify("  a  b  c  ") == "a-b-c"

    def test_leading_trailing_separators(self, mock_translit_file):
        assert slugify("-a-b-c-") == "a-b-c"

    def test_repeated_separators(self, mock_translit_file):
        assert slugify("a--b--c") == "a-b-c"

    def test_non_ascii_preserved_by_ignore(self, mock_translit_file):
        assert slugify("café", ignore="é") == "café"

    def test_integration_all_features(self, mock_translit_file):
        result = slugify(
            " 你好, World!  ",
            separator="_",
            lowercase=False,
            truncate=10,
            ignore="你"
        )
        assert result == "你_Hao_World"