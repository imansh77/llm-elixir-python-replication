import json
import os
import pytest
from unittest.mock import patch, mock_open

# Ensure slugify_data.json exists for import (module-level load)
# We create a minimal data file if not present, but per instructions we
# do not modify implementation. Tests assume slugify_data.json is present
# in the working directory as specified.

from implementation import slugify


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_studly_caps_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_no_break_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_dash(self):
        result = slugify("foo bar")
        assert result == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo    bar    baz") == "foo-bar-baz"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_alphanumeric_mixed(self):
        assert slugify("abc123 def456") == "abc123-def456"

    def test_special_characters_stripped(self):
        assert slugify("hello@world#test") == "hello-world-test"

    def test_multiple_punctuation_between_words(self):
        assert slugify("foo,,,bar") == "foo-bar"


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator_removes_spaces(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_separator_multi_character(self):
        assert slugify("Hello World", separator="---") == "hello---world"

    def test_invalid_separator_type_raises(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator=None)

    def test_empty_string_separator_still_valid_but_no_space_char(self):
        # empty string separator is falsy -> raises ValueError per implementation
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")


class TestSlugifyLowercaseOptions:
    def test_lowercase_true_default(self):
        assert slugify("HELLO") == "hello"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO", lowercase=False) == "HELLO"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MixedCase Words", lowercase=False) == "MixedCase-Words"


class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        result = slugify("call me maybe", truncate=13)
        assert result == "call-me-maybe"
        assert len(result) <= 13

    def test_truncate_cuts_whole_words_only(self):
        result = slugify("call me maybe", truncate=12)
        assert result == "call-me"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("hello world", truncate=1)
        # "hello" doesn't fit in 1 char, so no words fit
        assert result is None

    def test_truncate_two_chars(self):
        result = slugify("hello world", truncate=2)
        assert result is None

    def test_truncate_larger_than_string(self):
        result = slugify("hi", truncate=100)
        assert result == "hi"

    def test_truncate_invalid_type_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="abc")

    def test_truncate_zero_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_fits_first_word_exactly(self):
        result = slugify("abcde fghij", truncate=5)
        assert result == "abcde"


class TestSlugifyIgnoreOption:
    def test_ignore_as_string(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_as_list(self):
        result = slugify("foo@bar", ignore=["@"])
        assert result == "foo@bar"

    def test_ignore_multiple_chars_string(self):
        result = slugify("foo@bar#baz", ignore="@#")
        assert result == "foo@bar#baz"

    def test_ignore_multiple_chars_list(self):
        result = slugify("foo@bar#baz", ignore=["@", "#"])
        assert result == "foo@bar#baz"

    def test_ignore_none_default(self):
        result = slugify("foo@bar")
        assert result == "foo-bar"

    def test_ignore_invalid_type_raises(self):
        with pytest.raises(TypeError):
            slugify("foo bar", ignore=123)

    def test_ignore_empty_string(self):
        result = slugify("foo bar", ignore="")
        assert result == "foo-bar"

    def test_ignore_empty_list(self):
        result = slugify("foo bar", ignore=[])
        assert result == "foo-bar"

    def test_ignore_chars_not_present_in_string(self):
        result = slugify("foo bar", ignore="@#")
        assert result == "foo-bar"


class TestSlugifyUnicodeTransliteration:
    def test_accented_e(self):
        # 233 -> 'e' per spec example
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_mixed_language_input(self):
        result = slugify("Hello 你好 World")
        assert result == "hello-ni-hao-world"


class TestSlugifyTypeValidation:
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


class TestSlugifyRepeatedSeparators:
    def test_no_double_separators_in_output(self):
        result = slugify("foo   ---   bar")
        assert "--" not in result

    def test_strip_leading_trailing_separator(self):
        result = slugify("-foo-bar-")
        assert result == "foo-bar"

    def test_strip_leading_trailing_spaces_produce_clean_slug(self):
        result = slugify("...foo...bar...")
        assert result == "foo-bar"


class TestSlugifyCombinedOptions:
    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", separator="_", truncate=11)
        assert result == "call_me"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Foo@Bar", ignore="@", lowercase=False)
        assert result == "Foo@Bar"

    def test_ignore_with_truncate(self):
        result = slugify("foo@bar baz", ignore="@", truncate=7)
        assert result == "foo@bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello World Test", separator="_", lowercase=False, truncate=11
        )
        assert result == "Hello_World"


class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicitly(self):
        result = slugify("")
        assert result is None