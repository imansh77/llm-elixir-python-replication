"""
Comprehensive pytest test suite for the slugify implementation.

These tests mock the transliteration data file (slugify_data.json) so that
tests remain deterministic and do not depend on external state or file I/O.
"""
import json
import builtins
import io
import pytest
from unittest.mock import patch, mock_open

from implementation import slugify, load_transliteration_data


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_transliteration_data():
    """Sample transliteration data mimicking slugify_data.json contents."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "228": "shi ",    # placeholder for testing purposes (not real)
        "233": "e",       # é
        "19990": "shi ",  # 世
        "30028": "jie ",  # 界
    }


@pytest.fixture(autouse=True)
def mock_transliteration_file(sample_transliteration_data):
    """
    Automatically patch load_transliteration_data used inside slugify
    so tests don't require an actual slugify_data.json file on disk.
    """
    with patch(
        "implementation.load_transliteration_data",
        return_value=sample_transliteration_data,
    ):
        yield


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_custom_separator_empty_string(self):
        result = slugify("Madam, I'm Adam", separator="")
        assert result == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        result = slugify("StUdLy CaPs", lowercase=False)
        assert result == "StUdLy-CaPs"

    def test_truncate_option(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"

    def test_default_lowercase_true(self):
        result = slugify("FOO BAR")
        assert result == "foo-bar"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace_stripped(self):
        result = slugify("  foo   bar  ")
        assert result == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        result = slugify("foo     bar")
        assert result == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        result = slugify("foo\tbar\nbaz")
        assert result == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        result = slugify("     ")
        assert result is None


# ---------------------------------------------------------------------------
# Edge cases: empty / punctuation-only input
# ---------------------------------------------------------------------------

class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        result = slugify("")
        assert result is None

    def test_punctuation_only_returns_none(self):
        result = slugify("!!!???...")
        assert result is None

    def test_single_punctuation_character_returns_none(self):
        result = slugify(",")
        assert result is None

    def test_mixed_punctuation_and_whitespace_returns_none(self):
        result = slugify("   !!!   ,,,   ")
        assert result is None


# ---------------------------------------------------------------------------
# Transliteration / Unicode handling
# ---------------------------------------------------------------------------

class TestSlugifyTransliteration:
    def test_accented_character_transliterated(self):
        # é (codepoint 233) => "e" per sample_transliteration_data
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        # 你好 => "Ni Hao " => normalized/cleaned to "ni-hao"
        result = slugify("你好")
        assert result == "ni-hao"

    def test_ignore_preserves_specific_characters(self):
        # ignore list keeps 你 and 好 as-is; rest transliterated
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_with_string_argument(self):
        # ignore may also be provided as a single string of chars
        result = slugify("a&b", ignore="&")
        assert result == "a&b"


# ---------------------------------------------------------------------------
# Separator option variations
# ---------------------------------------------------------------------------

class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        result = slugify("Hello World", separator="_")
        assert result == "hello_world"

    def test_custom_separator_multi_character(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_separator_strip_from_edges(self):
        # Leading/trailing separator characters should be stripped
        result = slugify("  Hello World  ", separator="-")
        assert result == "hello-world"
        assert not result.startswith("-")
        assert not result.endswith("-")


# ---------------------------------------------------------------------------
# Truncate option variations
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_removes_trailing_word_that_does_not_fit(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_value_large_enough_keeps_full_slug(self):
        result = slugify("Call me maybe", truncate=100)
        assert result == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self):
        # With truncate=1, even the smallest word may not fit; expect None or empty result
        result = slugify("Hello World", truncate=1)
        assert result is None or result == ""

    def test_truncate_two_characters(self):
        # Only very short words might fit under truncate=2.
        result = slugify("Hi there", truncate=2)
        # "hi" has length 2, fits exactly with 0 separators added for first word.
        assert result in ("hi", None)

    def test_truncate_exact_fit(self):
        result = slugify("cat dog", truncate=3)
        assert result == "cat"


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestSlugifyLowercase:
    def test_lowercase_true_default_converts_case(self):
        result = slugify("MixedCASE Input")
        assert result == "mixedcase-input"

    def test_lowercase_false_preserves_original_case(self):
        result = slugify("MixedCASE Input", lowercase=False)
        assert result == "MixedCASE-Input"


# ---------------------------------------------------------------------------
# Combination of options
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_separator_and_truncate_combined(self):
        result = slugify("one two three four", separator="_", truncate=8)
        assert result == "one_two"

    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Foo Bar Baz", lowercase=False, separator=".")
        assert result == "Foo.Bar.Baz"

    def test_ignore_with_truncate(self):
        result = slugify("a#b c#d", ignore="#", truncate=3)
        assert result == "a#b"


# ---------------------------------------------------------------------------
# Numeric and alphanumeric input
# ---------------------------------------------------------------------------

class TestSlugifyAlphanumeric:
    def test_numbers_preserved(self):
        result = slugify("Top 10 Movies of 2024")
        assert result == "top-10-movies-of-2024"

    def test_only_numbers(self):
        result = slugify("12345")
        assert result == "12345"

    def test_alphanumeric_mixed_with_punctuation(self):
        result = slugify("Product #42!")
        assert result == "product-42"


# ---------------------------------------------------------------------------
# load_transliteration_data tests (helper function)
# ---------------------------------------------------------------------------

class TestLoadTransliterationData:
    def test_loads_json_content_correctly(self):
        sample_json = json.dumps({"233": "e"})
        with patch("builtins.open", mock_open(read_data=sample_json)):
            data = load_transliteration_data("fake_path.json")
        assert data == {"233": "e"}

    def test_raises_file_not_found_if_missing(self):
        with patch("builtins.open", side_effect=FileNotFoundError):
            with pytest.raises(FileNotFoundError):
                load_transliteration_data("nonexistent.json")

    def test_raises_json_decode_error_on_invalid_json(self):
        with patch("builtins.open", mock_open(read_data="not valid json")):
            with pytest.raises(json.JSONDecodeError):
                load_transliteration_data("bad.json")


# ---------------------------------------------------------------------------
# Return type validation
# ---------------------------------------------------------------------------

class TestSlugifyReturnType:
    def test_returns_string_on_valid_input(self):
        result = slugify("Valid Input")
        assert isinstance(result, str)

    def test_returns_none_type_on_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_return_value_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        allowed_chars = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed_chars)