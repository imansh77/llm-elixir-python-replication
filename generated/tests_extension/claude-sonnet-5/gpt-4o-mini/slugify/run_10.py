"""
Comprehensive pytest test suite for the `slugify` function.

The implementation under test is expected to be located in
`implementation.py` within the same directory as this test file.

These tests mock the `slugify_data.json` loading (via
`load_transliteration_data`) so the tests are deterministic and do not
depend on an actual file being present on disk, unless testing the real
file-loading behavior explicitly.
"""

import json
import builtins
import pytest
from unittest.mock import patch, mock_open

import implementation
from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_transliteration_data():
    """A sample transliteration map covering characters used in tests."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "19990": "Shi ",  # 世
        "30028": "Jie ",  # 界
        "233": "e",       # é
        "224": "a",       # à
    }


@pytest.fixture(autouse=True)
def mock_transliteration_loading(sample_transliteration_data):
    """
    Automatically mock `load_transliteration_data` for every test so that
    tests do not depend on an actual slugify_data.json file on disk.
    """
    with patch.object(
        implementation,
        "load_transliteration_data",
        return_value=sample_transliteration_data,
    ) as mocked:
        yield mocked


# ---------------------------------------------------------------------------
# Basic happy path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_internal_whitespace(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


# ---------------------------------------------------------------------------
# Empty / punctuation-only input
# ---------------------------------------------------------------------------

class TestSlugifyEmptyOrInvalid:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_char_separator(self):
        assert slugify("Hello World", separator="--") == "hello--world"


# ---------------------------------------------------------------------------
# Casing options
# ---------------------------------------------------------------------------

class TestSlugifyCasing:
    def test_lowercase_default_true(self):
        assert slugify("Hello World") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_mixed_case_words(self):
        result = slugify("MacBook Pro", lowercase=False)
        assert result == "MacBook-Pro"


# ---------------------------------------------------------------------------
# Truncation
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_removes_words_that_dont_fit(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_length(self):
        result = slugify("foo bar", truncate=7)
        assert result == "foo-bar"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_none_means_no_truncation(self):
        result = slugify("a somewhat longer sentence here", truncate=None)
        assert result == "a-somewhat-longer-sentence-here"

    def test_truncate_larger_than_string_length_no_effect(self):
        assert slugify("hi there", truncate=1000) == "hi-there"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnore:
    def test_ignore_preserves_specified_characters(self, sample_transliteration_data):
        # 你 (20320) and 好 (22909) preserved via ignore, remaining chars
        # transliterated using sample_transliteration_data.
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_with_string_argument(self):
        # ignore may be passed as a string as well as a list, per spec.
        result = slugify("a-b", ignore="-")
        assert result is not None
        assert "a" in result and "b" in result

    def test_ignore_empty_list_default_behavior(self):
        result = slugify("Hello World", ignore=[])
        assert result == "hello-world"


# ---------------------------------------------------------------------------
# Unicode / transliteration behavior
# ---------------------------------------------------------------------------

class TestSlugifyUnicode:
    def test_transliteration_of_accented_characters(self):
        # é (233) -> "e" per sample_transliteration_data
        result = slugify("café")
        assert result == "cafe"

    def test_transliteration_of_chinese_characters(self):
        # 你好 -> "ni-hao" using sample data (with trailing spaces stripped)
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_normalization_applied(self):
        # à (as a precomposed char, codepoint 224) transliterates via map
        result = slugify("à")
        assert result == "a"


# ---------------------------------------------------------------------------
# Combination of options
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=7)
        assert result == "one_two"

    def test_ignore_with_truncate(self, sample_transliteration_data):
        result = slugify("你好，世界", ignore=["你", "好"], truncate=6)
        assert result is not None
        assert len(result) <= 6 or result == "你好"


# ---------------------------------------------------------------------------
# Return type checks
# ---------------------------------------------------------------------------

class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_type_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_output_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "-"


# ---------------------------------------------------------------------------
# Numeric input handling
# ---------------------------------------------------------------------------

class TestSlugifyNumbers:
    def test_numbers_are_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"

    def test_numeric_only_string(self):
        assert slugify("12345") == "12345"


# ---------------------------------------------------------------------------
# Loading of transliteration data file (integration-style test)
# ---------------------------------------------------------------------------

class TestSlugifyDataLoading:
    def test_load_transliteration_data_reads_json_file(self):
        sample_json = json.dumps({"233": "e"})
        with patch("builtins.open", mock_open(read_data=sample_json)) as mocked_file:
            data = implementation.load_transliteration_data("slugify_data.json")
            mocked_file.assert_called_once_with(
                "slugify_data.json", "r", encoding="utf-8"
            )
            assert data == {"233": "e"}

    def test_slugify_calls_load_transliteration_data(self, mock_transliteration_loading):
        slugify("hello")
        mock_transliteration_loading.assert_called_once_with("slugify_data.json")


# ---------------------------------------------------------------------------
# Edge cases with special characters
# ---------------------------------------------------------------------------

class TestSlugifyEdgeCases:
    def test_string_with_only_ignored_characters(self):
        result = slugify("!!!", ignore=["!"])
        assert result == "!!!" or result is None

    def test_string_with_hyphens_already(self):
        result = slugify("already-a-slug")
        assert result == "already-a-slug"

    def test_string_with_underscores(self):
        result = slugify("snake_case_name")
        assert result is not None
        assert "snake" in result

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_multiple_consecutive_punctuation(self):
        assert slugify("wow!!! amazing???") == "wow-amazing"

    def test_mixed_case_with_numbers_and_punctuation(self):
        result = slugify("Product #42: The Best!")
        assert result == "product-42-the-best"