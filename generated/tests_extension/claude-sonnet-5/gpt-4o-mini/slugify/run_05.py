"""
Comprehensive pytest test suite for the slugify implementation.

This test module mocks the transliteration data file
('slugify_data.json') using unittest.mock, since the implementation
reads it from disk via `load_transliteration_data`.
"""

import json
import pytest
from unittest.mock import patch

from implementation import slugify, load_transliteration_data


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_transliteration_data():
    """Sample transliteration data mimicking slugify_data.json content."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "233": "e",       # é
        "19990": "Shi ",  # 世
        "23046": "Jie ",  # 界
    }


@pytest.fixture(autouse=True)
def mock_transliteration_file(sample_transliteration_data):
    """
    Automatically mock `load_transliteration_data` for every test so tests
    do not depend on an actual slugify_data.json file on disk.
    """
    with patch(
        "implementation.load_transliteration_data",
        return_value=sample_transliteration_data,
    ) as mocked:
        yield mocked


# ---------------------------------------------------------------------------
# Basic / Happy path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"

    def test_default_lowercase_true(self):
        result = slugify("HELLO WORLD")
        assert result == "hello-world"

    def test_basic_words_joined_with_separator(self):
        assert slugify("Call me maybe") == "call-me-maybe"

    def test_single_word(self):
        assert slugify("Python") == "python"

    def test_numbers_preserved(self):
        assert slugify("Python 3.10 release") == "python-310-release"


# ---------------------------------------------------------------------------
# Separator option
# ---------------------------------------------------------------------------

class TestSlugifySeparatorOption:
    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_underscore_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_multi_char_separator(self):
        assert slugify("Hello World", separator="--") == "hello--world"

    def test_separator_with_numbers(self):
        assert slugify("foo 123 bar", separator="_") == "foo_123_bar"


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestSlugifyLowercaseOption:
    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true_explicit(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_lowercase_default_behavior(self):
        assert slugify("MiXeD CaSe") == "mixed-case"


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestSlugifyTruncateOption:
    def test_truncate_basic_example(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_length_word_boundary(self):
        result = slugify("foo bar baz", truncate=7)
        assert result == "foo-bar"

    def test_truncate_small_value_may_return_none(self):
        result = slugify("foo bar", truncate=1)
        assert result is None

    def test_truncate_value_of_two(self):
        result = slugify("foo bar", truncate=2)
        # "foo" itself is length 3, exceeds truncate=2
        assert result is None

    def test_truncate_larger_than_string_length_no_effect(self):
        result = slugify("hello world", truncate=100)
        assert result == "hello-world"

    def test_truncate_single_word_fits(self):
        result = slugify("hello", truncate=5)
        assert result == "hello"

    def test_truncate_none_default_no_truncation(self):
        result = slugify("a very long sentence indeed")
        assert result == "a-very-long-sentence-indeed"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnoreOption:
    def test_ignore_preserves_specified_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_default(self):
        result = slugify("hello world")
        assert result == "hello-world"

    def test_ignore_punctuation_character(self):
        result = slugify("hello@world", ignore=["@"])
        assert "@" in result

    def test_ignore_string_type_argument(self):
        # ignore can be a string; `in` operator works char-wise on strings too
        result = slugify("hello@world", ignore="@")
        assert "@" in result


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        result = slugify("foo\tbar\nbaz")
        assert result == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        result = slugify("     ")
        assert result is None


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_punctuation_char_returns_none(self):
        assert slugify(",") is None

    def test_symbols_only_with_no_ignore_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_transliteration(self):
        result = slugify("café")
        assert result == "cafe"

    def test_string_with_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_unicode_normalization_applied(self):
        # 'é' expressed as combining accent (e + combining acute accent)
        combining_form = "e\u0301"
        result = slugify(combining_form)
        assert result == "e"


# ---------------------------------------------------------------------------
# Combined options
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("foo bar baz", separator="_", truncate=7)
        assert result == "foo_bar"

    def test_ignore_with_truncate(self):
        result = slugify("你好，世界", ignore=["你", "好"], truncate=6)
        # Only fitting words within truncate length using '-' separator
        assert result is not None
        assert len(result) <= 6 or "-" in result

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result == "Hello_World_123"


# ---------------------------------------------------------------------------
# Return type checks
# ---------------------------------------------------------------------------

class TestSlugifyReturnTypes:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_no_double_separators_in_output(self):
        result = slugify("foo,,,,bar")
        assert "--" not in result


# ---------------------------------------------------------------------------
# Data loading test
# ---------------------------------------------------------------------------

class TestLoadTransliterationData:
    def test_load_transliteration_data_reads_json(self, tmp_path):
        data = {"233": "e"}
        file_path = tmp_path / "slugify_data.json"
        file_path.write_text(json.dumps(data), encoding="utf-8")

        result = load_transliteration_data(str(file_path))

        assert result == data

    def test_load_transliteration_data_raises_on_missing_file(self, tmp_path):
        missing_path = tmp_path / "nonexistent.json"
        with pytest.raises(FileNotFoundError):
            load_transliteration_data(str(missing_path))