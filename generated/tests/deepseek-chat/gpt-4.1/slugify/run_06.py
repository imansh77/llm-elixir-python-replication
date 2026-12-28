import pytest
from implementation import slugify
from unittest.mock import patch

# Test data for mocking transliteration
TEST_TRANSLITERATION_MAP = {
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e",
}

class TestSlugifyBasicFunctionality:
    def test_basic_string(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("...!?") is None

    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_lowercase_default(self):
        assert slugify("UpperCase") == "uppercase"

    def test_lowercase_disabled(self):
        assert slugify("TestCase", lowercase=False) == "TestCase"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

class TestSlugifySpecialCharacters:
    @patch("implementation._TRANSLIT_MAP", TEST_TRANSLITERATION_MAP)
    def test_transliteration(self):
        assert slugify("你好") == "ni-hao"

    @patch("implementation._TRANSLIT_MAP", TEST_TRANSLITERATION_MAP)
    def test_ignored_characters(self):
        assert slugify("你好", ignore=["你"]) == "你-hao"

    @patch("implementation._TRANSLIT_MAP", TEST_TRANSLITERATION_MAP)
    def test_ignored_multiple_chars(self):
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_accented_characters(self):
        assert slugify("café") == "cafe"

class TestSlugifyTruncation:
    def test_truncate_simple(self):
        assert slugify("one two three", truncate=8) == "one-two"

    def test_truncate_exact_length(self):
        assert slugify("apple banana", truncate=12) == "apple-banana"

    def test_truncate_too_small(self):
        assert slugify("large", truncate=1) is None

    def test_truncate_edge_case(self):
        assert slugify("a b c d", truncate=5) == "a-b-c"

class TestSlugifyEdgeCases:
    def test_numeric_input(self):
        assert slugify("123") == "123"

    def test_mixed_alphanumeric(self):
        assert slugify("R2D2") == "r2d2"

    def test_repeated_separators(self):
        assert slugify("a--b  c") == "a-b-c"

    def test_separator_only_output(self):
        assert slugify("-.-") is None

    def test_leading_trailing_separators(self):
        assert slugify("-hello-world-") == "hello-world"

class TestSlugifyValidation:
    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("test", separator="")

    def test_invalid_truncate_value(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=0)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)