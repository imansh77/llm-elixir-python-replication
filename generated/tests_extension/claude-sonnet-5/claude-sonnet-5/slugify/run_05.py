"""Comprehensive pytest test suite for the slugify implementation."""

import pytest

from implementation import slugify


class TestSlugifyBasic:
    """Tests for basic, common slugify behavior."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_applied(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_alphanumeric_mixed(self):
        assert slugify("abc123XYZ") == "abc123xyz"


class TestSlugifyWhitespace:
    """Tests focused on whitespace handling."""

    def test_leading_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None

    def test_only_whitespace_and_newlines_returns_none(self):
        assert slugify("\t\n  \n") is None


class TestSlugifyEdgeCases:
    """Tests for edge cases like empty or punctuation-only inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_single_punctuation_character(self):
        assert slugify(".") is None

    def test_string_with_only_separators(self):
        assert slugify("---") is None


class TestSlugifySeparator:
    """Tests custom separator behavior."""

    def test_custom_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_custom_separator_multi_char(self):
        assert slugify("foo bar", separator="__") == "foo__bar"

    def test_empty_separator_joins_words(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_with_special_regex_chars(self):
        result = slugify("foo bar", separator=".")
        assert result == "foo.bar"


class TestSlugifyLowercase:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("HeLLo WoRLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HeLLo WoRLD", lowercase=False) == "HeLLo-WoRLD"

    def test_lowercase_false_with_numbers(self):
        assert slugify("ABC123", lowercase=False) == "ABC123"


class TestSlugifyTruncate:
    """Tests for the truncate option."""

    def test_truncate_exact_length(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_none_no_limit(self):
        assert slugify("a fairly long sentence here", truncate=None) == \
            "a-fairly-long-sentence-here"

    def test_truncate_very_small_value_may_return_none(self):
        # If no words fit within truncate, expect None
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_chars(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string(self):
        assert slugify("hi", truncate=100) == "hi"

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-1)

    def test_truncate_fits_single_word_exactly(self):
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_does_not_break_word(self):
        result = slugify("hello world", truncate=7)
        # "hello" fits (5 chars), "hello-world" (11) doesn't fit in 7
        assert result == "hello"


class TestSlugifyIgnore:
    """Tests for the ignore option."""

    def test_ignore_string_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string_type(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_none_default(self):
        assert slugify("hello world", ignore=None) == "hello-world"

    def test_ignore_preserves_special_char(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=123)

    def test_ignore_list_with_non_string_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=["a", 1])

    def test_ignore_preserves_multiple_special_chars(self):
        result = slugify("a#b$c", ignore=["#", "$"])
        assert result == "a#b$c"


class TestSlugifyTransliteration:
    """Tests for Unicode transliteration behavior."""

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result is not None
        assert all(c.isascii() or c == "-" for c in result)

    def test_accented_character_transliteration(self):
        result = slugify("café")
        assert result is not None
        assert result.isascii()

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result is not None
        assert all(c.isascii() or c == "-" for c in result)

    def test_accented_letters_common_case(self):
        result = slugify("résumé")
        assert result is not None
        assert result.isascii()


class TestSlugifyTypeValidation:
    """Tests for input type validation and error handling."""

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


class TestSlugifyOutputConstraints:
    """Tests ensuring output adheres to constraints (alphanumeric + separator only)."""

    def test_output_contains_only_alphanumeric_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "-"

    def test_output_with_custom_separator_constraint(self):
        result = slugify("foo bar baz", separator="_")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "_"

    def test_no_double_separators_in_output(self):
        result = slugify("foo,,,,bar")
        assert "--" not in result

    def test_no_leading_trailing_separator(self):
        result = slugify("  hello world  ")
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestSlugifyCombinedOptions:
    """Tests combining multiple options together."""

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe today", separator="_", truncate=12)
        assert result is not None
        assert len(result) <= 12
        assert "_" in result or len(result.split("_")) == 1

    def test_lowercase_false_with_truncate(self):
        result = slugify("Call Me Maybe", lowercase=False, truncate=8)
        assert result == "Call-Me" or result == "Call"

    def test_ignore_with_custom_separator(self):
        result = slugify("foo@bar baz", ignore="@", separator="_")
        assert result == "foo@bar_baz"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Foo@Bar", ignore="@", lowercase=False)
        assert result == "Foo@Bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! Test",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=None,
        )
        assert result is not None
        assert "_" in result
        assert result[0].isupper() or result[0].isdigit()


class TestSlugifyPunctuationHandling:
    """Tests for punctuation removal behavior."""

    def test_commas_removed(self):
        assert slugify("a,b,c") == "a-b-c"

    def test_exclamation_removed(self):
        assert slugify("wow!!!") == "wow"

    def test_question_mark_removed(self):
        assert slugify("really?") == "really"

    def test_parentheses_removed(self):
        assert slugify("(hello)") == "hello"

    def test_mixed_punctuation(self):
        assert slugify("hi; there: friend.") == "hi-there-friend"

    def test_hyphen_in_input_treated_as_separator(self):
        assert slugify("well-known fact") == "well-known-fact"

    def test_underscore_in_input_removed_unless_ignored(self):
        result = slugify("foo_bar")
        assert result == "foo-bar"

    def test_underscore_preserved_when_ignored(self):
        result = slugify("foo_bar", ignore="_")
        assert result == "foo_bar"