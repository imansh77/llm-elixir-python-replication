"""
Comprehensive pytest test suite for the `slugify` function.

The implementation under test is expected to be located in `implementation.py`
in the same directory as this test file, and depends on a `slugify_data.json`
file being present in the working directory for transliteration data.
"""

import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a `slugify_data.json` file exists in the working directory,
    since the implementation module loads it at import time.

    If a file already exists (e.g., provided by the environment), we leave it
    untouched. Otherwise, we create a minimal one covering characters used in
    these tests (e.g., Chinese transliterations and accented Latin letters).
    """
    filename = "slugify_data.json"
    created = False

    if not os.path.exists(filename):
        # Minimal transliteration map sufficient for our test cases.
        data = {
            "20320": "ni ",   # 你
            "22909": "hao ",  # 好
            "19990": "shi ",  # 世
            "22797": "jie ",  # 界 (approx, ensures fallback works)
            "26364": "jie ",  # not used directly but harmless
            "233": "e",       # é
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield

    if created and os.path.exists(filename):
        os.remove(filename)


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_internal_whitespace_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Test 123") == "test-123"

    def test_mixed_punctuation_and_words(self):
        assert slugify("Hello... World???") == "hello-world"

    def test_multiple_hyphens_in_input(self):
        result = slugify("foo--bar")
        assert result is not None
        assert "foo" in result and "bar" in result


class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_custom_multi_character_separator(self):
        result = slugify("Hello World", separator="__")
        assert result == "hello__world"


class TestSlugifyLowercase:
    def test_lowercase_true_default(self):
        assert slugify("MixedCASE Text") == "mixedcase-text"

    def test_lowercase_false_preserves_original_case(self):
        result = slugify("MixedCASE Text", lowercase=False)
        assert result == "MixedCASE-Text"

    def test_lowercase_false_with_all_upper(self):
        assert slugify("ALL CAPS", lowercase=False) == "ALL-CAPS"


class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_very_small_value_may_return_none(self):
        # With truncate=1, likely no whole word fits, expect None or minimal slug.
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_that_fits_single_word(self):
        result = slugify("hello world", truncate=5)
        assert result == "hello"

    def test_truncate_larger_than_string_no_effect(self):
        result = slugify("hello world", truncate=100)
        assert result == "hello-world"

    def test_truncate_none_default_no_truncation(self):
        long_text = "this is a fairly long sentence for testing truncation defaults"
        result = slugify(long_text)
        assert result == "this-is-a-fairly-long-sentence-for-testing-truncation-defaults"


class TestSlugifyIgnore:
    def test_ignore_list_of_chars_preserved(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result is not None
        assert "你好" in result

    def test_ignore_string_argument(self):
        # ignore as a plain string should be treated as list of individual chars
        result = slugify("你好，世界", ignore="你好")
        assert result is not None
        assert "你好" in result

    def test_ignore_empty_defaults_to_no_ignore(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"

    def test_ignore_none_default(self):
        result = slugify("Hello, World!", ignore=None)
        assert result == "hello-world"

    def test_ignore_preserves_special_ascii_character(self):
        result = slugify("foo@bar", ignore=["@"])
        assert result == "foo@bar"

    def test_ignore_char_not_in_string_has_no_effect(self):
        result = slugify("Hello World", ignore=["#"])
        assert result == "hello-world"


class TestSlugifyUnicode:
    def test_accented_character_transliterated(self):
        # 'é' (codepoint 233) should transliterate to 'e' per data file.
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result is not None
        # Should not contain raw Chinese characters after transliteration
        assert "你" not in result
        assert "好" not in result

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None
        assert all(ord(c) < 128 or c == "-" for c in result)


class TestSlugifyReturnType:
    def test_returns_string_for_valid_input(self):
        result = slugify("valid input")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_result_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert all(c in allowed for c in result)


class TestSlugifyCombinedOptions:
    def test_combined_separator_lowercase_truncate(self):
        result = slugify(
            "The Quick Brown Fox Jumps",
            separator="_",
            lowercase=True,
            truncate=15,
        )
        assert result is not None
        assert "_" in result or result.isalnum()
        assert len(result) <= 15

    def test_combined_ignore_and_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"

    def test_combined_all_options(self):
        result = slugify(
            "  Hello,   World! Testing 123  ",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert len(result) <= 20
        assert " " not in result


class TestSlugifyIdempotency:
    def test_slugify_is_deterministic(self):
        text = "Hello, World! This is a Test."
        result1 = slugify(text)
        result2 = slugify(text)
        assert result1 == result2

    def test_slugify_of_already_slugified_string(self):
        text = "already-slugified-string"
        assert slugify(text) == text