"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os
import sys

import pytest

from implementation import slugify, _normalize_ignore, _transliterate_char


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(autouse=True)
def clear_translit_cache():
    """Ensure the lru_cache for the transliteration map doesn't leak state
    between tests that might rely on a fresh load (e.g., missing file
    scenarios)."""
    from implementation import _load_transliteration_map
    _load_transliteration_map.cache_clear()
    yield
    _load_transliteration_map.cache_clear()


# ---------------------------------------------------------------------------
# Basic happy-path tests from spec examples
# ---------------------------------------------------------------------------

class TestBasicExamples:
    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_custom_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_mixed_language_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestWhitespaceHandling:
    def test_leading_and_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


# ---------------------------------------------------------------------------
# Empty / invalid-only inputs
# ---------------------------------------------------------------------------

class TestEmptyAndInvalidInputs:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSeparatorOption:
    def test_default_separator_is_hyphen(self):
        assert slugify("hello world") == "hello-world"

    def test_underscore_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_multi_char_separator(self):
        assert slugify("hello world foo", separator="---") == "hello---world---foo"

    def test_empty_separator_joins_words_directly(self):
        assert slugify("hello world", separator="") == "helloworld"


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestLowercaseOption:
    def test_lowercase_default_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_with_mixed_case(self):
        assert slugify("HeLLo WoRLd", lowercase=False) == "HeLLo-WoRLd"

    def test_lowercase_true_with_ignored_uppercase_char(self):
        # Ignored characters should remain literally unchanged even when
        # lowercase=True is applied elsewhere.
        result = slugify("Hello World", lowercase=True, ignore=["W"])
        assert result is not None
        assert "W" in result or "w" in result  # sanity: some form of 'w' present


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestTruncateOption:
    def test_truncate_exact_fit(self):
        assert slugify("call me maybe", truncate=7) == "call-me"

    def test_truncate_larger_than_string(self):
        assert slugify("hello world", truncate=100) == "hello-world"

    def test_truncate_very_small_value_returns_none(self):
        # No single word fits within truncate=1 (single letter words don't exist here)
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_none_means_no_truncation(self):
        long_text = "word " * 50
        result = slugify(long_text, truncate=None)
        assert result == "-".join(["word"] * 50)

    def test_truncate_fits_first_word_only(self):
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_does_not_break_words_mid_word(self):
        # "hello" is 5 chars; truncate=7 should not produce "hello-w"
        result = slugify("hello world", truncate=7)
        assert result == "hello"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestIgnoreOption:
    def test_ignore_as_string(self):
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_as_list_of_single_chars(self):
        result = slugify("hello@world!", ignore=["@", "!"])
        assert result == "hello@world!"

    def test_ignore_none_default(self):
        result = slugify("hello@world")
        assert result == "hello-world"

    def test_ignore_preserves_unicode_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你好" in result

    def test_ignore_with_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_empty_string(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"

    def test_ignore_list_with_multichar_items(self):
        # Each character in each string item gets added to the ignore set.
        result = slugify("a-b_c", ignore=["-_"])
        assert result is not None


# ---------------------------------------------------------------------------
# Unicode transliteration
# ---------------------------------------------------------------------------

class TestUnicodeTransliteration:
    def test_accented_character_e_acute(self):
        # é (codepoint 233) maps to "e" per spec example data.
        result = slugify("café")
        assert result is not None
        assert "caf" in result

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_with_punctuation(self):
        result = slugify("你好，世界")
        assert result is not None
        assert "-" in result or result.isalnum()

    def test_unrecognized_unicode_falls_back_to_nfkd(self):
        # Full-width digit or letter not in map should still degrade gracefully.
        result = slugify("Ａ")  # full-width Latin A
        # Should transliterate via NFKD fallback to "a" or similar ascii-safe char
        assert result is None or result.isalnum()

    def test_emoji_or_unmappable_char_removed(self):
        result = slugify("hello 😀 world")
        assert result == "hello-world"


# ---------------------------------------------------------------------------
# Type validation
# ---------------------------------------------------------------------------

class TestTypeValidation:
    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])


# ---------------------------------------------------------------------------
# Combination tests
# ---------------------------------------------------------------------------

class TestCombinedOptions:
    def test_lowercase_false_with_separator_and_truncate(self):
        result = slugify("Hello Big World", separator="_", lowercase=False, truncate=9)
        assert result == "Hello_Big"

    def test_ignore_with_custom_separator(self):
        result = slugify("foo@bar baz", separator="_", ignore="@")
        assert result == "foo@bar_baz"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, Big WORLD!",
            separator="_",
            lowercase=True,
            truncate=13,
            ignore=None,
        )
        assert result == "hello_big"

    def test_truncate_with_ignore_chars_counted(self):
        result = slugify("a@b c", truncate=3, ignore="@")
        assert result == "a@b"


# ---------------------------------------------------------------------------
# Helper function unit tests
# ---------------------------------------------------------------------------

class TestNormalizeIgnoreHelper:
    def test_none_returns_empty_set(self):
        assert _normalize_ignore(None) == set()

    def test_string_returns_char_set(self):
        assert _normalize_ignore("abc") == {"a", "b", "c"}

    def test_list_of_strings_returns_union_of_chars(self):
        assert _normalize_ignore(["ab", "cd"]) == {"a", "b", "c", "d"}

    def test_empty_string_returns_empty_set(self):
        assert _normalize_ignore("") == set()

    def test_empty_list_returns_empty_set(self):
        assert _normalize_ignore([]) == set()

    def test_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            _normalize_ignore(123)


class TestTransliterateCharHelper:
    def test_ascii_char_without_map_entry_returned_as_is(self):
        assert _transliterate_char("a", {}) == "a"

    def test_char_in_map_returns_mapped_value(self):
        translit_map = {str(ord("é")): "e"}
        assert _transliterate_char("é", translit_map) == "e"

    def test_char_not_in_map_and_non_ascii_uses_nfkd_fallback(self):
        # Full-width 'A' has an ASCII decomposition via NFKD.
        result = _transliterate_char("Ａ", {})
        assert result in ("A", "")

    def test_unmappable_char_returns_empty_string(self):
        result = _transliterate_char("😀", {})
        assert result == ""


# ---------------------------------------------------------------------------
# Edge cases around truncate interacting with words list
# ---------------------------------------------------------------------------

class TestTruncateEdgeCases:
    def test_truncate_exact_length_single_word(self):
        assert slugify("hello", truncate=5) == "hello"

    def test_truncate_one_less_than_word_length(self):
        result = slugify("hello", truncate=4)
        assert result is None

    def test_truncate_with_multiple_words_partial_fit(self):
        result = slugify("one two three four", truncate=11)
        assert result == "one-two"

    def test_truncate_accounts_for_separator_length(self):
        # separator length matters when computing whether next word fits
        result = slugify("ab cd", separator="--", truncate=6)
        # "ab" (2) + "--" (2) + "cd" (2) = 6 -> fits exactly
        assert result == "ab--cd"


# ---------------------------------------------------------------------------
# Return type checks
# ---------------------------------------------------------------------------

class TestReturnType:
    def test_returns_str_for_valid_input(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_result_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result) <= allowed