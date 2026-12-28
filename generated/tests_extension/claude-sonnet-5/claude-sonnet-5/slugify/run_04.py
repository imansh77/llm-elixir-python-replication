"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os

import pytest

from implementation import slugify, _load_transliteration_map, _normalize_ignore


class TestSlugifyBasic:
    """Tests for basic slugification behavior."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO") == "hello"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_multiple_words(self):
        assert slugify("The Quick Brown Fox") == "the-quick-brown-fox"


class TestWhitespaceHandling:
    """Tests for whitespace edge cases."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_multiple_consecutive_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_single_space(self):
        assert slugify(" ") is None


class TestEmptyAndInvalidInput:
    """Tests for empty or invalid inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_only_symbols_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_non_str_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello"])


class TestSeparatorOption:
    """Tests for the separator option."""

    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="__") == "hello__world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_separator_with_multiple_words(self):
        assert slugify("one two three", separator=".") == "one.two.three"


class TestLowercaseOption:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("UPPER CASE") == "upper-case"

    def test_lowercase_false_preserves_case(self):
        assert slugify("UPPER CASE", lowercase=False) == "UPPER-CASE"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MiXeD CaSe", lowercase=False) == "MiXeD-CaSe"


class TestTruncateOption:
    """Tests for the truncate option."""

    def test_truncate_exact_length(self):
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_cuts_at_word_boundary(self):
        result = slugify("hello world foo", truncate=11)
        assert result == "hello-world"

    def test_truncate_small_value_may_return_none(self):
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_value_two(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string_length(self):
        assert slugify("hi", truncate=100) == "hi"

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate=-1)

    def test_truncate_zero(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_with_custom_separator(self):
        result = slugify("hello world foo", separator="_", truncate=11)
        assert result == "hello_world"

    def test_truncate_none_no_truncation(self):
        long_text = "word " * 50
        result = slugify(long_text, truncate=None)
        assert result == "-".join(["word"] * 50)


class TestIgnoreOption:
    """Tests for the ignore option."""

    def test_ignore_string_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string_type(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("hello world")
        assert result == "hello-world"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=12345)

    def test_ignore_empty_list(self):
        assert slugify("hello world", ignore=[]) == "hello-world"

    def test_ignore_preserves_punctuation_char(self):
        result = slugify("hello@world", ignore=["@"])
        assert "@" in result

    def test_ignore_list_of_multi_char_strings(self):
        result = slugify("你好，世界", ignore=["你好"])
        assert result == "你好-shi-jie"


class TestUnicodeTransliteration:
    """Tests for Unicode transliteration behavior."""

    def test_chinese_transliteration(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character(self):
        result = slugify("café")
        assert result is not None
        assert all(c.isalnum() or c == "-" for c in result)

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None
        # should not contain the original CJK chars if not in ignore list
        assert "你" not in result
        assert "好" not in result

    def test_only_alphanumeric_ascii(self):
        result = slugify("abc123")
        assert result == "abc123"

    def test_numbers_preserved(self):
        result = slugify("Version 2.0")
        assert result == "version-2-0"


class TestOutputConstraints:
    """Tests ensuring output constraints hold."""

    def test_output_contains_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "-"

    def test_output_with_custom_separator_only_alnum_and_sep(self):
        result = slugify("Hello, World!", separator="_")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "_"

    def test_no_double_separators(self):
        result = slugify("foo,,,,bar")
        assert result == "foo-bar"

    def test_no_leading_trailing_separator(self):
        result = slugify(",,,hello,,,world,,,")
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestHelperFunctions:
    """Tests for internal helper functions."""

    def test_normalize_ignore_none(self):
        assert _normalize_ignore(None) == []

    def test_normalize_ignore_string(self):
        assert _normalize_ignore("ab") == ["a", "b"]

    def test_normalize_ignore_list(self):
        assert _normalize_ignore(["a", "bc"]) == ["a", "b", "c"]

    def test_normalize_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            _normalize_ignore(123)

    def test_load_transliteration_map_returns_dict(self):
        result = _load_transliteration_map()
        assert isinstance(result, dict)


class TestSlugifyDataFile:
    """Tests related to the slugify_data.json data file."""

    def test_data_file_exists_or_empty_map_used(self):
        # Even if the file doesn't exist, the function should not crash.
        result = slugify("café")
        assert result is None or isinstance(result, str)

    def test_data_file_is_valid_json_if_present(self, tmp_path):
        module_dir = os.path.dirname(os.path.abspath(
            __import__("implementation").__file__))
        data_path = os.path.join(module_dir, "slugify_data.json")
        if os.path.exists(data_path):
            with open(data_path, encoding="utf-8") as f:
                data = json.load(f)
            assert isinstance(data, dict)


class TestEdgeCases:
    """Additional edge case tests."""

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_digit(self):
        assert slugify("5") == "5"

    def test_string_with_hyphens_already(self):
        assert slugify("already-a-slug") == "already-a-slug"

    def test_string_with_underscores(self):
        result = slugify("snake_case_name")
        assert result is not None

    def test_very_long_string(self):
        long_string = "word " * 1000
        result = slugify(long_string)
        assert result == "-".join(["word"] * 1000)

    def test_numeric_only_string(self):
        assert slugify("12345") == "12345"

    def test_mixed_numeric_and_alpha(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_special_chars_between_words(self):
        assert slugify("foo@#$%bar") == "foo-bar"

    def test_newlines_and_tabs_only(self):
        assert slugify("\n\t\n") is None

    def test_string_with_emoji(self):
        result = slugify("hello 😀 world")
        # emoji has no ASCII fallback, should be dropped but words remain
        assert result == "hello-world"

    def test_repeated_punctuation_collapses(self):
        assert slugify("foo!!!bar???baz") == "foo-bar-baz"


class TestReturnTypes:
    """Tests verifying return type contracts."""

    def test_returns_str_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_none_type_check_explicit(self):
        assert slugify("") is None