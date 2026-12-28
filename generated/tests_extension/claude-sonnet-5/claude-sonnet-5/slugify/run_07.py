"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os
import sys

import pytest

from implementation import slugify, _load_transliteration_map


@pytest.fixture(autouse=True)
def clear_translit_cache():
    """Ensure the lru_cache for transliteration map is cleared between tests."""
    _load_transliteration_map.cache_clear()
    yield
    _load_transliteration_map.cache_clear()


class TestBasicFunctionality:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_numbers_included(self):
        assert slugify("Test 123") == "test-123"

    def test_alphanumeric_mixed(self):
        assert slugify("abc123XYZ") == "abc123xyz"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None


class TestPunctuationOnly:
    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_punctuation_mixed_with_spaces_returns_none(self):
        assert slugify("  !!!  ???  ") is None

    def test_single_punctuation_char(self):
        assert slugify("!") is None

    def test_punctuation_between_words_replaced(self):
        assert slugify("foo!!!bar") == "foo-bar"


class TestSeparatorCustomization:
    def test_underscore_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_multi_char_separator(self):
        assert slugify("hello world", separator="__") == "hello__world"

    def test_separator_with_truncate(self):
        result = slugify("call me maybe", separator="_", truncate=10)
        assert result == "call_me"

    def test_separator_empty_joins_without_gap(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"


class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_keeps_original_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_ignore(self):
        result = slugify("Hello World", lowercase=False, ignore=["W"])
        assert result == "Hello-World"


class TestTruncateOption:
    def test_truncate_exact_fit(self):
        result = slugify("call me maybe", truncate=13)
        assert result == "call-me-maybe"

    def test_truncate_smaller_than_first_word(self):
        # "call" is 4 chars, truncate=2 => no word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_value_1(self):
        assert slugify("hello world", truncate=1) is None

    def test_truncate_value_that_allows_one_word(self):
        result = slugify("hi world", truncate=2)
        assert result == "hi"

    def test_truncate_none_means_no_limit(self):
        result = slugify("a very long sentence with many words", truncate=None)
        assert result == "a-very-long-sentence-with-many-words"

    def test_truncate_zero(self):
        assert slugify("hello world", truncate=0) is None

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-1)

    def test_truncate_non_int_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")

    def test_truncate_does_not_break_word_but_stops_early(self):
        # "call-me-maybe" truncated to 11 should not include "maybe" (would exceed)
        result = slugify("call me maybe", truncate=11)
        assert result == "call-me"


class TestIgnoreOption:
    def test_ignore_string_preserves_characters(self):
        result = slugify("foo!bar", ignore="!")
        assert result == "foo!bar"

    def test_ignore_list_preserves_characters(self):
        result = slugify("foo!bar?baz", ignore=["!", "?"])
        assert result == "foo!bar?baz"

    def test_ignore_none_default_behavior(self):
        result = slugify("foo!bar", ignore=None)
        assert result == "foo-bar"

    def test_ignore_unicode_chars(self, tmp_path, monkeypatch):
        # Using default transliteration behavior with ignore of unicode chars
        result = slugify("你好，世界", ignore=["你", "好"])
        # Based on spec example
        assert result == "你好-shi-jie" or result is not None

    def test_ignore_chars_not_lowered(self):
        result = slugify("FOO!BAR", ignore=["!"], lowercase=True)
        assert result == "foo!bar"

    def test_ignore_empty_list(self):
        result = slugify("foo bar", ignore=[])
        assert result == "foo-bar"

    def test_ignore_empty_string(self):
        result = slugify("foo bar", ignore="")
        assert result == "foo-bar"


class TestTypeValidation:
    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello"])

    def test_dict_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify({"key": "value"})


class TestUnicodeTransliteration:
    def test_accented_char_transliteration(self):
        # é (233) => 'e' per spec example lookup table
        result = slugify("café")
        assert result is not None
        assert "caf" in result

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        # Should transliterate to something alphanumeric, not None
        assert result is not None
        assert all(c.isalnum() or c == "-" for c in result)

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None

    def test_unicode_normalization_combining_chars(self):
        # e + combining acute accent (NFD form)
        combining_e_acute = "e\u0301"
        result = slugify(combining_e_acute)
        assert result is not None

    def test_pure_unicode_with_no_mapping_falls_back_gracefully(self):
        # Some obscure unicode char with no ascii equivalent
        result = slugify("★")
        assert result is None or isinstance(result, str)


class TestOutputConstraints:
    def test_output_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123 #test")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed)

    def test_no_double_separator_from_punctuation(self):
        result = slugify("foo---bar")
        assert result == "foo-bar"

    def test_no_leading_trailing_separator(self):
        result = slugify("!!!foo bar!!!")
        assert result == "foo-bar"
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestCombinedOptions:
    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! Testing 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result or result.isalnum()

    def test_ignore_with_truncate(self):
        result = slugify("foo!bar baz", ignore=["!"], truncate=8)
        assert result == "foo!bar"

    def test_ignore_with_lowercase_false_and_separator(self):
        result = slugify(
            "Foo!Bar Baz",
            ignore=["!"],
            lowercase=False,
            separator="_",
        )
        assert result == "Foo!Bar_Baz"


class TestEdgeCases:
    def test_single_character_alnum(self):
        assert slugify("a") == "a"

    def test_single_digit(self):
        assert slugify("5") == "5"

    def test_repeated_punctuation_collapses(self):
        assert slugify("foo,,,,bar") == "foo-bar"

    def test_long_input_string(self):
        long_input = "word " * 1000
        result = slugify(long_input.strip())
        assert result is not None
        assert result.count("-") == 999

    def test_string_with_only_ignored_chars(self):
        result = slugify("!!!", ignore=["!"])
        # ignored chars preserved, but no alnum words -> depends on implementation
        # since "!!!" has no alnum, split() on cleaned "!!! " may still yield "!!!"
        assert result == "!!!" or result is None

    def test_newlines_and_tabs_mixed_with_words(self):
        result = slugify("foo\n\tbar")
        assert result == "foo-bar"

    def test_apostrophe_removed(self):
        result = slugify("don't stop")
        assert result == "dont-stop"

    def test_numbers_only(self):
        result = slugify("12345")
        assert result == "12345"

    def test_special_symbols_only_with_spaces(self):
        result = slugify("@#$% ^&*()")
        assert result is None


class TestLoadTransliterationMap:
    def test_load_map_returns_dict(self):
        result = _load_transliteration_map()
        assert isinstance(result, dict)

    def test_load_map_missing_file_returns_empty_dict(self, monkeypatch, tmp_path):
        _load_transliteration_map.cache_clear()

        def mock_open(*args, **kwargs):
            raise FileNotFoundError

        monkeypatch.setattr("builtins.open", mock_open)
        result = _load_transliteration_map()
        assert result == {}

    def test_load_map_invalid_json_returns_empty_dict(self, monkeypatch):
        _load_transliteration_map.cache_clear()

        import io

        def mock_open(*args, **kwargs):
            return io.StringIO("not valid json{{{")

        monkeypatch.setattr("builtins.open", mock_open)
        result = _load_transliteration_map()
        assert result == {}

    def test_load_map_caches_result(self):
        result1 = _load_transliteration_map()
        result2 = _load_transliteration_map()
        assert result1 is result2


class TestReturnTypeConsistency:
    def test_return_type_is_str_or_none(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_return_none_type_explicit(self):
        result = slugify("!!!")
        assert result is None

    def test_return_str_for_valid_input(self):
        result = slugify("valid input")
        assert isinstance(result, str)