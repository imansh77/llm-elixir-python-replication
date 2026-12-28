"""
Comprehensive pytest test suite for the slugify implementation.

This test file expects:
1. A file named 'implementation.py' in the same directory containing the
   `slugify` function.
2. A file named 'slugify_data.json' in the same directory (or wherever
   the implementation expects it), providing the transliteration map.

Since the implementation loads 'slugify_data.json' relative to the
implementation module's directory at import time, we ensure that file
exists before importing the implementation.
"""

import json
import os
import sys
import pytest

# Ensure slugify_data.json exists alongside implementation.py before import,
# since the module loads it at import time.
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_FILE = os.path.join(_THIS_DIR, 'slugify_data.json')

_MINIMAL_TRANSLIT_DATA = {
    "20320": "Ni ",
    "22909": "Hao ",
    "19990": "Shi ",
    "30028": "Jie ",
    "233": "e",
    "252": "u",
}


def _ensure_data_file():
    """Create slugify_data.json if it doesn't already exist."""
    if not os.path.exists(_DATA_FILE):
        with open(_DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(_MINIMAL_TRANSLIT_DATA, f)
        return True
    return False


_created_data_file = _ensure_data_file()

from implementation import slugify  # noqa: E402


class TestBasicSlugify:
    """Tests for basic, common slugify use cases."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removal_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"


class TestWhitespaceHandling:
    """Tests dealing with whitespace edge cases."""

    def test_leading_and_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None


class TestPunctuationHandling:
    """Tests around punctuation-only or punctuation-heavy input."""

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_mixed_punctuation_and_words(self):
        assert slugify("Hello!!! World???") == "hello-world"

    def test_commas_and_periods_removed(self):
        assert slugify("one, two. three!") == "one-two-three"

    def test_special_symbols_removed(self):
        assert slugify("price: $5.00 @ store #1") == "price-5-00-store-1"


class TestSeparatorOption:
    """Tests for custom separator configurations."""

    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="--") == "hello--world"

    def test_empty_separator_joins_words(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_invalid_separator_none_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=None)

    def test_invalid_separator_non_string_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=123)


class TestLowercaseOption:
    """Tests for the lowercase option."""

    def test_lowercase_true_converts_all_lower(self):
        assert slugify("HELLO WORLD", lowercase=True) == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_mixed_case_preserved(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


class TestTruncateOption:
    """Tests for truncate behavior."""

    def test_truncate_exact_length_fit(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_very_small_value_may_return_none(self):
        # With truncate=1, no word fits together with separator logic
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_characters(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_none_means_no_limit(self):
        result = slugify("a very long sentence with many words", truncate=None)
        assert result == "a-very-long-sentence-with-many-words"

    def test_truncate_larger_than_slug_length_no_effect(self):
        result = slugify("short text", truncate=1000)
        assert result == "short-text"

    def test_truncate_does_not_break_word_mid_way(self):
        result = slugify("abcdef ghijkl", truncate=8)
        # "abcdef" has length 6; adding "-g" would exceed 8, so only "abcdef"
        assert result == "abcdef"
        assert len(result) <= 8

    def test_truncate_only_first_word_fits(self):
        result = slugify("apple banana cherry", truncate=5)
        assert result == "apple"


class TestIgnoreOption:
    """Tests for the ignore option preserving specific characters."""

    def test_ignore_as_list_preserves_unicode_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string_preserves_chars(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_transliterates_everything(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_ignore_ascii_punctuation_preserved(self):
        result = slugify("hello_world", ignore=["_"])
        assert result == "hello_world"

    def test_ignore_invalid_type_raises(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_empty_list_behaves_like_none(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_empty_string_behaves_like_none(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"


class TestUnicodeTransliteration:
    """Tests for Unicode transliteration behavior."""

    def test_mixed_language_transliterated(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_transliterated_or_removed(self):
        # 'é' (233) is in the minimal data map as 'e'
        result = slugify("café")
        assert result in ("cafe", "caf")  # depends on NFKD decomposition handling

    def test_unknown_unicode_char_skipped(self):
        # A character with no transliteration entry and non-ASCII should be dropped
        weird_char = chr(0x1F600)  # emoji, unlikely in map
        result = slugify(f"hello {weird_char} world")
        assert result == "hello-world"

    def test_unicode_normalization_applied(self):
        # NFKD normalization should decompose accented chars
        composed = "é"  # single codepoint
        decomposed = "e\u0301"  # e + combining acute accent
        result_composed = slugify(composed)
        result_decomposed = slugify(decomposed)
        # Both should behave consistently (decomposed accent mark stripped)
        assert result_composed == result_decomposed


class TestInputValidation:
    """Tests for input validation and type errors."""

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

    def test_dict_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify({"key": "value"})


class TestReturnTypeAndNone:
    """Tests validating the None-return contract and output type."""

    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_for_only_symbols(self):
        assert slugify("@#$%^&*()") is None

    def test_slug_contains_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert all(c in allowed for c in result)


class TestNumbersInInput:
    """Tests to confirm numeric characters are preserved correctly."""

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_numbers_only_input(self):
        assert slugify("12345") == "12345"

    def test_alphanumeric_mixed(self):
        assert slugify("Item42 Version3") == "item42-version3"


class TestComplexScenarios:
    """Integration-style tests combining multiple options."""

    def test_combined_separator_and_lowercase_false(self):
        result = slugify("Hello World Foo", separator="_", lowercase=False)
        assert result == "Hello_World_Foo"

    def test_combined_truncate_and_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=7)
        assert result == "one_two"

    def test_combined_ignore_and_lowercase_false(self):
        result = slugify("你好 World", ignore=["你", "好"], lowercase=False)
        assert result == "你好-World"

    def test_combined_all_options(self):
        result = slugify(
            "你好，世界 Test",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=["你", "好"],
        )
        assert result is not None
        assert "你好" in result
        assert len(result) <= 20

    def test_long_sentence_default_options(self):
        text = "The Quick Brown Fox Jumps Over The Lazy Dog"
        expected = "the-quick-brown-fox-jumps-over-the-lazy-dog"
        assert slugify(text) == expected


class TestEdgeCasesAdditional:
    """Additional edge cases for robustness."""

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_punctuation_char_returns_none(self):
        assert slugify("!") is None

    def test_whitespace_and_punctuation_mixed_returns_none(self):
        assert slugify("   !!!   ???   ") is None

    def test_string_with_only_separator_char(self):
        # A lone hyphen (a valid ASCII punctuation) should be dropped as punctuation
        result = slugify("-")
        assert result is None

    def test_repeated_separators_in_input(self):
        result = slugify("foo---bar")
        assert result == "foo-bar"

    def test_numbers_with_punctuation(self):
        result = slugify("3.14 is pi")
        assert result == "3-14-is-pi"


@pytest.fixture(scope="session", autouse=True)
def cleanup_data_file():
    """
    Clean up the auto-generated slugify_data.json after the test session
    if this test module created it (to avoid polluting the repo when it
    wasn't originally present).
    """
    yield
    if _created_data_file and os.path.exists(_DATA_FILE):
        try:
            os.remove(_DATA_FILE)
        except OSError:
            pass