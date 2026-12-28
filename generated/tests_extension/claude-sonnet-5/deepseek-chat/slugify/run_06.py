"""
Comprehensive pytest test suite for the slugify function.

The implementation under test is located in 'implementation.py'
in the same directory as this test file.
"""

import json
import os
import pytest

from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure that a slugify_data.json file exists alongside implementation.py,
    containing at least the transliteration entries needed by the tests.

    This fixture creates the file if it doesn't already exist, and leaves
    any pre-existing file untouched (to avoid clobbering real data).
    """
    impl_dir = os.path.dirname(os.path.abspath(
        __import__("implementation").__file__
    ))
    data_path = os.path.join(impl_dir, "slugify_data.json")

    created = False
    if not os.path.exists(data_path):
        data = {
            "20320": "ni ",   # 你
            "22909": "hao ",  # 好
            "19990": "shi ",  # 世
            "30028": "jie ",  # 界
            "233": "e",       # é
        }
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield

    if created:
        os.remove(data_path)


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_removes_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Item 42") == "item-42"

    def test_alphanumeric_mix(self):
        assert slugify("abc123def456") == "abc123def456"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None

    def test_only_whitespace_and_tabs_returns_none(self):
        assert slugify("\t\n  \t") is None


# ---------------------------------------------------------------------------
# Empty / invalid input edge cases
# ---------------------------------------------------------------------------

class TestSlugifyEmptyAndInvalidInput:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_none_like_punctuation_combo_returns_none(self):
        assert slugify(",.;:'\"") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("Hello World", separator="__") == "hello__world"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_separator_dot(self):
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_not_leaking_at_edges(self):
        result = slugify("  Hello World  ", separator="-")
        assert not result.startswith("-")
        assert not result.endswith("-")


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestSlugifyLowercase:
    def test_lowercase_true_default(self):
        assert slugify("Hello World") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_mixed_case_and_punct(self):
        assert slugify("HeLLo, WoRLD!", lowercase=False) == "HeLLo-WoRLD"


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_large_value_no_effect(self):
        assert slugify("call me maybe", truncate=1000) == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self):
        # If no word fits within truncate, may return None or minimal slug.
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_chars(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_none_default(self):
        assert slugify("hello world") == "hello-world"

    def test_truncate_does_not_break_word_mid_way(self):
        result = slugify("abcdef ghijkl", truncate=8)
        # Should not cut "abcdef" into "abcdefg" style partial words
        assert result in ("abcdef", None)

    def test_truncate_zero_has_no_effect(self):
        # truncate=0 is falsy in the "truncate > 0" check, so no truncation applied
        assert slugify("hello world", truncate=0) == "hello-world"

    def test_truncate_negative_has_no_effect(self):
        assert slugify("hello world", truncate=-5) == "hello-world"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnore:
    def test_ignore_single_character_as_string(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_list_of_characters(self):
        result = slugify("foo@bar#baz", ignore=["@", "#"])
        assert "@" in result
        assert "#" in result

    def test_ignore_chinese_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default_behavior(self):
        assert slugify("foo@bar") == "foo-bar"

    def test_ignore_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_char_not_present_in_string(self):
        assert slugify("foo bar", ignore=["@"]) == "foo-bar"

    def test_ignore_preserves_punctuation_exactly(self):
        result = slugify("foo.bar", ignore=["."])
        assert result == "foo.bar"


# ---------------------------------------------------------------------------
# Unicode transliteration
# ---------------------------------------------------------------------------

class TestSlugifyUnicodeTransliteration:
    def test_chinese_transliteration(self):
        assert slugify("你好") == "ni-hao"

    def test_chinese_sentence_with_punctuation(self):
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_accented_character_transliteration(self):
        # "café" -> "cafe" via the "é" -> "e" mapping in slugify_data.json
        assert slugify("café") == "cafe"

    def test_mixed_ascii_and_unicode(self):
        result = slugify("Hello 你好")
        assert result == "hello-ni-hao"


# ---------------------------------------------------------------------------
# Combined option interactions
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_lowercase_false_and_custom_separator(self):
        assert slugify("Hello World", lowercase=False, separator="_") == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", separator="_", truncate=10)
        assert result == "call_me"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Foo@Bar", ignore=["@"], lowercase=False)
        assert result == "Foo@Bar"

    def test_ignore_with_truncate(self):
        result = slugify("foo@bar@baz", ignore=["@"], truncate=7)
        assert result is not None
        assert len(result) <= 7

    def test_all_options_combined(self):
        result = slugify(
            "Hello, 你好 World!",
            separator="_",
            lowercase=False,
            truncate=50,
            ignore=["你", "好"],
        )
        assert result is not None
        assert "你好" in result
        assert "_" in result


# ---------------------------------------------------------------------------
# Type / return value checks
# ---------------------------------------------------------------------------

class TestSlugifyReturnTypes:
    def test_return_type_is_str_on_valid_input(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_return_type_is_none_on_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_result_contains_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        allowed_chars = set(result)
        for ch in allowed_chars:
            assert ch.isalnum() or ch == "-"


# ---------------------------------------------------------------------------
# Additional edge cases
# ---------------------------------------------------------------------------

class TestSlugifyAdditionalEdgeCases:
    def test_string_with_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_string_with_hyphens_already(self):
        assert slugify("already-a-slug") == "already-a-slug"

    def test_string_with_underscores(self):
        result = slugify("foo_bar")
        # underscore is not alnum, treated as separator/removed
        assert result == "foo-bar" or result == "foobar"

    def test_repeated_punctuation_collapses(self):
        assert slugify("foo!!!bar") == "foo-bar"

    def test_single_character_input(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character_returns_none(self):
        assert slugify("!") is None

    def test_string_with_mixed_case_no_lowercase_option_changes(self):
        assert slugify("aBcDe") == "abcde"

    def test_long_string_no_truncate(self):
        text = " ".join(["word"] * 50)
        result = slugify(text)
        assert result == "-".join(["word"] * 50)

    def test_non_breaking_punctuation_between_words(self):
        assert slugify("foo/bar") == "foo-bar"

    def test_apostrophe_removed(self):
        assert slugify("don't stop") == "dont-stop"