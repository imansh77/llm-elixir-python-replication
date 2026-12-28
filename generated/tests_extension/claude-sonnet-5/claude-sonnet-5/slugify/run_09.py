"""Comprehensive pytest tests for the slugify implementation."""

import json
import os
import pytest

from implementation import slugify


@pytest.fixture
def data_file_path():
    """Return the path where slugify_data.json is expected to live."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'slugify_data.json')


class TestBasicFunctionality:
    """Tests for basic, expected use cases of slugify."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"

    def test_multiple_words(self):
        assert slugify("The Quick Brown Fox") == "the-quick-brown-fox"


class TestWhitespaceHandling:
    """Tests for whitespace cleanup edge cases."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestEmptyAndInvalidInput:
    """Tests for empty or punctuation-only inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_mixed_punctuation_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_symbols_and_spaces_only_returns_none(self):
        assert slugify("!!! ??? ...") is None


class TestTypeValidation:
    """Tests ensuring TypeError is raised for invalid input types."""

    def test_non_string_input_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify(["hello"])

    def test_non_string_separator_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("hello world", separator=123)

    def test_non_bool_lowercase_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("hello world", lowercase="yes")

    def test_non_int_truncate_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("hello world", truncate="10")

    def test_invalid_ignore_type_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_list_with_non_string_items_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=["a", 1])


class TestTruncation:
    """Tests for the truncate option."""

    def test_truncate_exact_fit(self):
        result = slugify("call me maybe", truncate=13)
        assert result == "call-me-maybe"

    def test_truncate_cuts_off_last_word(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_very_small_value_returns_none(self):
        # "call" doesn't fit within truncate=1, so no words selected
        result = slugify("call me maybe", truncate=1)
        assert result is None

    def test_truncate_two_characters(self):
        # "me" is 2 chars and fits exactly if it's first word considered.
        result = slugify("me call maybe", truncate=2)
        assert result == "me"

    def test_truncate_none_means_no_truncation(self):
        result = slugify("a fairly long sentence here", truncate=None)
        assert result == "a-fairly-long-sentence-here"

    def test_truncate_larger_than_string_length(self):
        result = slugify("short", truncate=100)
        assert result == "short"

    def test_truncate_zero_means_no_truncation_applied(self):
        # truncate > 0 check means truncate=0 skips truncation logic
        result = slugify("hello world", truncate=0)
        assert result == "hello-world"

    def test_truncate_with_negative_value_skips_truncation(self):
        result = slugify("hello world", truncate=-5)
        assert result == "hello-world"


class TestIgnoreOption:
    """Tests for the ignore option (string or list)."""

    def test_ignore_as_string_preserves_characters(self):
        result = slugify("foo_bar", ignore="_")
        assert result == "foo_bar"

    def test_ignore_as_list_preserves_characters(self):
        result = slugify("foo_bar-baz", ignore=["_", "-"])
        assert "_" in result
        assert "-" in result

    def test_ignore_unicode_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("foo_bar")
        # underscore not alphanumeric, gets replaced with separator
        assert result == "foo-bar"

    def test_ignore_preserves_case_when_lowercase_true(self):
        result = slugify("FOO_Bar", ignore="_")
        # ignored chars preserved literally, others lowercased
        assert result == "foo_bar"

    def test_ignore_empty_string(self):
        result = slugify("foo bar", ignore="")
        assert result == "foo-bar"

    def test_ignore_empty_list(self):
        result = slugify("foo bar", ignore=[])
        assert result == "foo-bar"


class TestTransliteration:
    """Tests for Unicode transliteration behavior."""

    def test_chinese_characters_transliterated(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_transliteration(self):
        # é -> e based on spec example (codepoint 233 maps to "e")
        result = slugify("café")
        assert result is not None
        assert "e" in result

    def test_ascii_only_input_unaffected_by_transliteration(self):
        result = slugify("hello world")
        assert result == "hello-world"

    def test_mixed_ascii_and_unicode(self):
        result = slugify("hello 你好")
        assert result == "hello-ni-hao"


class TestSeparatorOption:
    """Tests for custom separator behavior."""

    def test_custom_separator_underscore(self):
        result = slugify("hello world", separator="_")
        assert result == "hello_world"

    def test_custom_separator_multi_char(self):
        result = slugify("hello world foo", separator="__")
        assert result == "hello__world__foo"

    def test_empty_separator_joins_words_directly(self):
        result = slugify("hello world", separator="")
        assert result == "helloworld"

    def test_separator_with_truncate(self):
        result = slugify("hello world foo bar", separator="_", truncate=11)
        assert result == "hello_world"


class TestCasingOption:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        result = slugify("HELLO WORLD")
        assert result == "hello-world"

    def test_lowercase_false_preserves_case(self):
        result = slugify("HELLO WORLD", lowercase=False)
        assert result == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        result = slugify("StUdLy CaPs", lowercase=False)
        assert result == "StUdLy-CaPs"

    def test_lowercase_true_with_ignore(self):
        result = slugify("Foo_BAR", ignore="_", lowercase=True)
        assert result == "foo_bar"


class TestOutputConstraints:
    """Tests verifying output only contains valid characters."""

    def test_output_contains_only_alphanumeric_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed)

    def test_numbers_preserved(self):
        result = slugify("Product 123 Version 2")
        assert result == "product-123-version-2"

    def test_special_characters_removed(self):
        result = slugify("email@example.com")
        assert result is not None
        assert "@" not in result
        assert "." not in result


class TestEdgeCases:
    """Additional edge cases."""

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_string_with_newlines_and_tabs_only(self):
        assert slugify("\n\t\n") is None

    def test_repeated_punctuation_between_words(self):
        result = slugify("foo!!!bar")
        assert result == "foo-bar"

    def test_slug_with_hyphens_in_original_removed_unless_ignored(self):
        result = slugify("well-known-issue")
        assert result == "well-known-issue"

    def test_unicode_normalization_combining_characters(self):
        # e + combining acute accent (NFKD) - not in map, falls back to NFKD normalize
        combining_e_acute = "e\u0301"
        result = slugify(combining_e_acute)
        assert result is not None

    def test_long_sentence_no_truncate(self):
        text = "this is a really long sentence used for testing purposes"
        expected = "this-is-a-really-long-sentence-used-for-testing-purposes"
        assert slugify(text) == expected

    def test_input_with_only_ignored_characters(self):
        result = slugify("!!!", ignore="!")
        assert result == "!!!"


class TestDataFileIntegration:
    """Tests that check the presence of transliteration data file."""

    def test_data_file_exists(self, data_file_path):
        assert os.path.exists(data_file_path), (
            "slugify_data.json should be present for transliteration"
        )

    def test_data_file_is_valid_json(self, data_file_path):
        with open(data_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        assert isinstance(data, dict)

    def test_data_file_contains_expected_sample_keys(self, data_file_path):
        with open(data_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # These are documented in the spec's example
        for key in ("20320", "22909", "233"):
            assert key in data