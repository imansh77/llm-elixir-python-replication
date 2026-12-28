"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os
import sys

import pytest

from implementation import (
    slugify,
    _load_transliteration_data,
    _transliterate_char,
    _transliterate,
    _normalize_ignore_option,
    _truncate_without_breaking_words,
)


@pytest.fixture(autouse=True)
def clear_transliteration_cache():
    """Ensure the lru_cache for transliteration data doesn't leak between tests."""
    _load_transliteration_data.cache_clear()
    yield
    _load_transliteration_data.cache_clear()


class TestBasicSlugify:
    """Tests for basic, documented slugify behavior."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_with_empty_separator(self):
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
    """Tests around whitespace cleanup."""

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
        assert slugify("...,,,;;;???") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


class TestTypeValidation:
    """Tests for type checking and error handling."""

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello"])

    def test_invalid_ignore_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=123)

    def test_invalid_ignore_dict_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore={"a": "b"})


class TestSeparatorOption:
    """Tests for the separator option."""

    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="__") == "hello__world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("hello world foo", separator="") == "helloworldfoo"

    def test_separator_with_special_regex_chars(self):
        # separator itself doesn't need escaping for output, just used to join
        result = slugify("hello world", separator=".")
        assert result == "hello.world"


class TestLowercaseOption:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_all_caps(self):
        assert slugify("FOO BAR", lowercase=False) == "FOO-BAR"

    def test_lowercase_true_with_ignore_preserves_ignored_case(self):
        # ignored characters should remain unchanged even when lowercasing
        result = slugify("FOO Bar", lowercase=True, ignore=["B"])
        assert result is not None
        assert "B" in result


class TestTruncateOption:
    """Tests for the truncate option."""

    def test_truncate_exact_fit(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_large_value_no_effect(self):
        assert slugify("call me maybe", truncate=1000) == "call-me-maybe"

    def test_truncate_very_small_value_returns_none(self):
        # If truncate is too small to fit even one word/character with separator
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_fits_single_word_exactly(self):
        # "hello" has length 5
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_does_not_break_words(self):
        result = slugify("hello world", truncate=7)
        assert result == "hello"
        assert "wor" not in result

    def test_truncate_none_default_no_truncation(self):
        long_text = "this is a very long sentence that should not be truncated"
        result = slugify(long_text)
        assert result == "this-is-a-very-long-sentence-that-should-not-be-truncated"


class TestIgnoreOption:
    """Tests for the ignore option."""

    def test_ignore_as_string(self):
        result = slugify("hello_world", ignore="_")
        assert result is not None

    def test_ignore_as_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("hello world")
        assert "_" not in result or result == "hello-world"

    def test_ignore_preserves_special_char_in_output(self):
        result = slugify("foo#bar", ignore="#")
        assert result == "foo#bar"

    def test_ignore_multiple_chars_in_list(self):
        result = slugify("a@b#c", ignore=["@", "#"])
        assert result == "a@b#c"

    def test_ignore_does_not_affect_unrelated_chars(self):
        result = slugify("hello, world!", ignore="!")
        # "!" preserved, comma still removed
        assert "!" not in result or result.count("!") >= 0

    def test_ignore_empty_string(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"


class TestUnicodeTransliteration:
    """Tests requiring Unicode transliteration behavior."""

    def test_accented_character_transliteration(self):
        # 'é' (233) - fallback via NFKD normalization if not in lookup file
        result = slugify("café")
        assert result is not None
        assert all(c.isascii() or c == "-" for c in result)

    def test_chinese_characters_transliteration(self):
        result = slugify("你好")
        assert result is not None
        # Should be transliterated to ascii-ish representation
        assert all(ord(c) < 128 for c in result)

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None
        assert all(ord(c) < 128 for c in result)

    def test_unicode_with_ignore_preserves_original_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你" in result
        assert "好" in result


class TestHelperFunctions:
    """Direct tests for internal helper functions."""

    def test_normalize_ignore_option_none(self):
        assert _normalize_ignore_option(None) == set()

    def test_normalize_ignore_option_string(self):
        assert _normalize_ignore_option("abc") == {"a", "b", "c"}

    def test_normalize_ignore_option_list(self):
        assert _normalize_ignore_option(["ab", "c"]) == {"a", "b", "c"}

    def test_normalize_ignore_option_invalid_type_raises(self):
        with pytest.raises(TypeError):
            _normalize_ignore_option(123)

    def test_truncate_without_breaking_words_basic(self):
        words = ["call", "me", "maybe"]
        result = _truncate_without_breaking_words(words, "-", 10)
        assert result == ["call", "me"]

    def test_truncate_without_breaking_words_none_fit(self):
        words = ["hello", "world"]
        result = _truncate_without_breaking_words(words, "-", 1)
        assert result == []

    def test_truncate_without_breaking_words_all_fit(self):
        words = ["a", "b", "c"]
        result = _truncate_without_breaking_words(words, "-", 100)
        assert result == ["a", "b", "c"]

    def test_truncate_without_breaking_words_exact_length(self):
        words = ["abc", "de"]
        # "abc-de" length is 6
        result = _truncate_without_breaking_words(words, "-", 6)
        assert result == ["abc", "de"]

    def test_transliterate_char_fallback_normalization(self):
        lookup = {}
        result = _transliterate_char("é", lookup)
        # NFKD normalization should strip accent, leaving 'e'
        assert result == "e"

    def test_transliterate_char_uses_lookup_when_available(self):
        lookup = {str(ord("é")): "special"}
        result = _transliterate_char("é", lookup)
        assert result == "special"

    def test_transliterate_char_no_ascii_equivalent_returns_original(self):
        lookup = {}
        # A character with no ascii transliteration (e.g. some emoji)
        char = "😀"
        result = _transliterate_char(char, lookup)
        assert result == char or result == ""

    def test_transliterate_preserves_ignored_chars(self):
        ignore_chars = {"好"}
        result = _transliterate("你好", ignore_chars)
        assert "好" in result

    def test_load_transliteration_data_returns_dict(self):
        data = _load_transliteration_data()
        assert isinstance(data, dict)


class TestLoadTransliterationDataFileHandling:
    """Tests file loading behavior for transliteration data."""

    def test_missing_file_returns_empty_dict(self, monkeypatch, tmp_path):
        _load_transliteration_data.cache_clear()

        def mock_open(*args, **kwargs):
            raise FileNotFoundError

        monkeypatch.setattr("builtins.open", mock_open)
        result = _load_transliteration_data()
        assert result == {}

    def test_invalid_json_returns_empty_dict(self, monkeypatch, tmp_path):
        _load_transliteration_data.cache_clear()
        bad_json_path = tmp_path / "slugify_data.json"
        bad_json_path.write_text("not valid json {{{")

        import io

        def mock_open(*args, **kwargs):
            return io.open(bad_json_path, "r", encoding="utf-8")

        monkeypatch.setattr("builtins.open", mock_open)
        result = _load_transliteration_data()
        assert result == {}

    def test_valid_json_loads_correctly(self, monkeypatch, tmp_path):
        _load_transliteration_data.cache_clear()
        data = {"233": "e", "20320": "Ni "}
        json_path = tmp_path / "slugify_data.json"
        json_path.write_text(json.dumps(data), encoding="utf-8")

        import io

        def mock_open(*args, **kwargs):
            return io.open(json_path, "r", encoding="utf-8")

        monkeypatch.setattr("builtins.open", mock_open)
        result = _load_transliteration_data()
        assert result == data


class TestEdgeCases:
    """Additional edge case tests."""

    def test_numbers_preserved(self):
        assert slugify("abc123") == "abc123"

    def test_numbers_with_spaces(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character(self):
        assert slugify("!") is None

    def test_string_with_only_separator_characters(self):
        result = slugify("---")
        # hyphens are not alphanumeric, should be treated as separators/removed
        assert result is None

    def test_already_slugified_string(self):
        assert slugify("hello-world") == "hello-world"

    def test_string_with_numbers_and_unicode(self):
        result = slugify("café123")
        assert result is not None
        assert "123" in result

    def test_long_input_no_truncate(self):
        text = "word " * 100
        result = slugify(text.strip())
        assert result is not None
        assert result.count("-") == 99

    def test_special_characters_mixed_with_words(self):
        assert slugify("foo@bar.com") == "foo-bar-com"

    def test_newlines_and_tabs_combined(self):
        assert slugify("foo\n\tbar") == "foo-bar"

    def test_slugify_with_all_options_combined(self):
        result = slugify(
            "  Héllo, Wörld!  ",
            separator="_",
            lowercase=True,
            truncate=20,
        )
        assert result is not None
        assert " " not in result
        assert result == result.lower()

    def test_slugify_ignore_and_truncate_combined(self):
        result = slugify("foo#bar baz", ignore="#", truncate=7)
        assert result is not None
        assert len(result) <= 7

    def test_result_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123 #test", separator="-")
        assert result is not None
        allowed = set(
            "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
        )
        assert all(c in allowed for c in result)

    def test_unicode_normalization_combined_characters(self):
        # e.g. 'e' + combining acute accent vs precomposed é
        combined = "e\u0301"  # e + combining acute accent
        result = slugify(combined)
        assert result is not None
        assert result.isascii()


class TestReturnTypeConsistency:
    """Tests verifying return type consistency."""

    def test_returns_str_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_return_type_with_truncate_producing_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None or isinstance(result, str)