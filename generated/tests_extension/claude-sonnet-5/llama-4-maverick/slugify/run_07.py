"""
Comprehensive pytest test suite for the `slugify` implementation.

The tests assume `implementation.py` exists in the same directory and
that a `slugify_data.json` file is present in the working directory
(as required by the implementation under test), since the module-level
loading occurs at import time.
"""
import json
import os
import re
import sys
import pytest

# Ensure a slugify_data.json exists in the current working directory
# before importing the implementation, since the implementation loads
# it at import time via a module-level call.
SLUGIFY_DATA_PATH = "slugify_data.json"


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure slugify_data.json exists for the duration of the test session.
    If it doesn't already exist, create a minimal one with data needed
    for the specification examples (e.g., Chinese characters, accented e).
    Clean up only if we created it.
    """
    created = False
    data = {
        "20320": "ni ",   # 你
        "22909": "hao ",  # 好
        "231": "shi ",    # placeholder, not accurate but for safety
        "19990": "shi ",  # 世
        "30028": "jie ",  # 界
        "233": "e",       # é
    }

    if not os.path.exists(SLUGIFY_DATA_PATH):
        with open(SLUGIFY_DATA_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield

    if created and os.path.exists(SLUGIFY_DATA_PATH):
        os.remove(SLUGIFY_DATA_PATH)


from implementation import slugify


class TestSlugifyBasic:
    """Basic happy-path tests derived from the specification examples."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_removes_trailing_word(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_is_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"


class TestSlugifyWhitespace:
    """Tests related to whitespace handling."""

    def test_leading_and_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestSlugifyEdgeCases:
    """Known edge cases from the specification."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Item 123") == "item-123"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123XYZ") == "abc123xyz"

    def test_very_small_truncate_may_eliminate_all_words(self):
        # With extremely small truncate values, no word may fit resulting in None
        result = slugify("Call me maybe", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_may_eliminate_all_words(self):
        result = slugify("Call me maybe", truncate=2)
        assert result is None or len(result) <= 2


class TestSlugifySeparator:
    """Tests for custom separator behavior."""

    def test_custom_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_custom_separator_dot(self):
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_custom_multi_char_separator(self):
        result = slugify("foo bar", separator="--")
        assert result == "foo--bar"

    def test_empty_separator_removes_spaces_entirely(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"


class TestSlugifyCasing:
    """Tests for lowercase/uppercase handling."""

    def test_lowercase_default_true(self):
        assert slugify("Foo Bar") == "foo-bar"

    def test_lowercase_explicit_true(self):
        assert slugify("Foo Bar", lowercase=True) == "foo-bar"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("Foo Bar", lowercase=False) == "Foo-Bar"

    def test_all_caps_with_lowercase_false(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"


class TestSlugifyTruncate:
    """Tests focused on the truncate behavior."""

    def test_truncate_exact_fit(self):
        result = slugify("call me", truncate=7)
        assert result == "call-me"

    def test_truncate_none_by_default(self):
        long_string = "this is a very long string that should not be truncated"
        result = slugify(long_string)
        assert result == "this-is-a-very-long-string-that-should-not-be-truncated"

    def test_truncate_larger_than_string_length(self):
        assert slugify("short text", truncate=1000) == "short-text"

    def test_truncate_cuts_at_word_boundary_not_mid_word(self):
        result = slugify("one two three four", truncate=12)
        # Should not break "three" mid-word; only whole words included.
        assert "three" not in result or result.endswith("three") is False or len(result) <= 12
        for word in result.split("-"):
            assert word in ["one", "two", "three", "four"]


class TestSlugifyIgnore:
    """Tests for the ignore option preserving specific characters."""

    def test_ignore_string_preserves_characters(self):
        result = slugify("foo_bar", ignore="_")
        assert result == "foo_bar"

    def test_ignore_list_preserves_characters(self):
        result = slugify("foo_bar-baz", ignore=["_"])
        assert "_" in result

    def test_ignore_does_not_affect_unrelated_text(self):
        result = slugify("hello, world!", ignore=["!"])
        assert "!" not in result  # '!' isn't in original alnum content anyway
        assert result == "hello-world"

    def test_ignore_chinese_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result.startswith("你好")

    def test_ignore_empty_list_behaves_like_no_ignore(self):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"

    def test_ignore_none_default(self):
        assert slugify("Hello, World!", ignore=None) == "hello-world"


class TestSlugifyUnicodeTransliteration:
    """Tests for Unicode transliteration and normalization."""

    def test_accented_character_transliterated(self):
        # é (U+00E9) should be transliterated based on slugify_data.json
        result = slugify("café")
        assert result is not None
        assert "é" not in result

    def test_chinese_characters_transliterated_without_ignore(self):
        result = slugify("你好")
        assert result is not None
        # Should not contain raw Chinese characters
        assert "你" not in result
        assert "好" not in result

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None
        assert "，" not in result


class TestSlugifyTypeValidation:
    """Tests verifying type validation behavior."""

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


class TestSlugifyReturnType:
    """Tests verifying the correct return type of the function."""

    def test_returns_string_for_valid_input(self):
        result = slugify("valid input")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_return_type_none_when_empty(self):
        assert slugify("") is None


class TestSlugifyPunctuationHandling:
    """Additional tests for punctuation removal."""

    def test_apostrophes_removed(self):
        assert slugify("It's a test") == "its-a-test"

    def test_multiple_punctuation_marks(self):
        assert slugify("Wow!!! Really??") == "wow-really"

    def test_hyphens_in_input_preserved_as_word_separators(self):
        result = slugify("well-known fact")
        assert result == "well-known-fact"

    def test_special_symbols_removed(self):
        assert slugify("100% pure @wesome") == "100-pure-wesome"


class TestSlugifyIdempotency:
    """Tests to check that slugifying an already-slugified string returns the same string."""

    def test_idempotent_on_already_slugified_string(self):
        first_pass = slugify("Hello, World!")
        second_pass = slugify(first_pass)
        assert first_pass == second_pass

    def test_idempotent_with_custom_separator(self):
        first_pass = slugify("foo bar baz", separator="_")
        second_pass = slugify(first_pass, separator="_")
        assert first_pass == second_pass