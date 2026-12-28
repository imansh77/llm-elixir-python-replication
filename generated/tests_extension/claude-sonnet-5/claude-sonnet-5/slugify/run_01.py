"""Comprehensive pytest test suite for the slugify implementation.

Tests cover basic functionality, options (separator, lowercase, truncate,
ignore), edge cases, and error handling as described in the specification.
"""

import json
import os
import pytest

from implementation import slugify, _load_transliteration_map


@pytest.fixture(autouse=True)
def clear_transliteration_cache():
    """Ensures the lru_cache for the transliteration map is cleared
    between tests, in case tests mock file loading."""
    _load_transliteration_map.cache_clear()
    yield
    _load_transliteration_map.cache_clear()


class TestBasicFunctionality:
    """Tests for standard, expected use cases of slugify."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_behavior(self):
        assert slugify("HELLO") == "hello"

    def test_default_separator_is_hyphen(self):
        assert slugify("hello world") == "hello-world"

    def test_multiple_words_join_with_separator(self):
        assert slugify("one two three") == "one-two-three"


class TestWhitespaceHandling:
    """Tests for whitespace cleanup behavior."""

    def test_leading_and_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_repeated_internal_whitespace_collapsed(self):
        assert slugify("foo    bar") == "foo-bar"


class TestEmptyAndInvalidInput:
    """Tests for edge cases involving empty or invalid input."""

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
    """Tests for customizing the separator option."""

    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="__") == "hello__world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_separator_with_single_word(self):
        assert slugify("hello", separator="_") == "hello"


class TestLowercaseOption:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("Hello World") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_all_caps(self):
        assert slugify("HELLO", lowercase=False) == "HELLO"

    def test_lowercase_true_with_mixed_case(self):
        assert slugify("HeLLo WoRLD", lowercase=True) == "hello-world"


class TestTruncateOption:
    """Tests for the truncate option behavior."""

    def test_truncate_exact_fit(self):
        result = slugify("call me maybe", truncate=7)
        assert result == "call-me"

    def test_truncate_removes_trailing_word_that_does_not_fit(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_very_small_value_returns_none(self):
        # No single word or separator combination fits within length 1
        # unless a word of length 1 exists.
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_value_of_two(self):
        # "hello" and "world" are both longer than 2, so nothing fits.
        result = slugify("hello world", truncate=2)
        assert result is None

    def test_truncate_allows_single_short_word(self):
        result = slugify("hi there", truncate=2)
        assert result == "hi"

    def test_truncate_none_means_no_limit(self):
        long_text = "this is a very long sentence with many words"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-very-long-sentence-with-many-words"

    def test_truncate_non_positive_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_non_integer_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=3.5)

    def test_truncate_bool_raises_value_error(self):
        # bool is technically an int subtype but should be rejected.
        with pytest.raises(ValueError):
            slugify("hello world", truncate=True)

    def test_truncate_string_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")


class TestIgnoreOption:
    """Tests for the ignore option behavior."""

    def test_ignore_single_character_as_string(self):
        result = slugify("hello_world", ignore="_")
        assert result == "hello_world"

    def test_ignore_list_of_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default_behavior(self):
        result = slugify("hello world", ignore=None)
        assert result == "hello-world"

    def test_ignore_non_string_non_list_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_list_with_non_string_item_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=["a", 1])

    def test_ignore_preserves_case_of_ignored_char_when_lowercase_true(self):
        # The ignored character should remain unchanged, bypassing
        # lowercase conversion, per the implementation logic.
        result = slugify("HELLO_World", ignore="_", lowercase=True)
        assert result == "hello_world"

    def test_ignore_empty_string_behaves_like_no_ignore(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"

    def test_ignore_tuple_of_characters(self):
        result = slugify("hello_world-test", ignore=("_", "-"))
        assert "_" in result
        assert "-" in result


class TestUnicodeTransliteration:
    """Tests for Unicode transliteration using slugify_data.json."""

    def test_accented_character_transliterated(self):
        # Codepoint 233 ("é") maps to "e" per the spec example.
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        # 你好 => "ni hao" based on spec example codepoints.
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        # Should transliterate what it can; unknown chars become spaces
        # which are then treated as word separators.
        assert result is not None
        assert all(c.isalnum() or c == '-' for c in result)

    def test_ascii_only_input_unaffected(self):
        result = slugify("hello world")
        assert result == "hello-world"

    def test_unknown_unicode_character_becomes_separator(self):
        # A character with no ASCII value and not in the transliteration
        # map should be treated as whitespace (word separator).
        # Using a rare unicode character unlikely to be in the map.
        rare_char = "\U0001F600"  # emoji, unlikely mapped
        result = slugify(f"hello{rare_char}world")
        assert result == "hello-world"


class TestReturnTypeAndStructure:
    """Tests to verify output type and structural constraints."""

    def test_return_type_is_str_for_valid_input(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_return_type_is_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_output_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == '-'

    def test_output_with_custom_separator_only_contains_allowed_chars(self):
        result = slugify("Hello, World!", separator="_")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == '_'


class TestNumericInput:
    """Tests involving numeric characters within strings."""

    def test_numbers_preserved_in_slug(self):
        assert slugify("Room 101") == "room-101"

    def test_numbers_only_input(self):
        assert slugify("12345") == "12345"

    def test_alphanumeric_mixed(self):
        assert slugify("Version 2.0 Release") == "version-2-0-release"


class TestCombinedOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe today", separator="_", truncate=11)
        assert result == "call_me"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello_World", ignore="_", lowercase=False)
        assert result == "Hello_World"

    def test_ignore_with_truncate(self):
        result = slugify("foo_bar baz", ignore="_", truncate=7)
        assert result == "foo_bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello_World and more",
            separator="-",
            lowercase=False,
            truncate=11,
            ignore="_",
        )
        assert result == "Hello_World"


class TestPunctuationHandling:
    """Tests for varied punctuation removal scenarios."""

    def test_question_mark_removed(self):
        assert slugify("What is this?") == "what-is-this"

    def test_multiple_punctuation_marks(self):
        assert slugify("Wow!!! Really???") == "wow-really"

    def test_hyphens_in_input_treated_as_separators(self):
        assert slugify("well-known-fact") == "well-known-fact"

    def test_underscores_removed_without_ignore(self):
        assert slugify("hello_world") == "hello-world"

    def test_special_symbols_removed(self):
        assert slugify("100% pure #win @home") == "100-pure-win-home"


class TestLoadTransliterationMap:
    """Tests for the internal transliteration map loader function."""

    def test_load_transliteration_map_returns_dict(self):
        result = _load_transliteration_map()
        assert isinstance(result, dict)

    def test_load_transliteration_map_keys_are_ints(self):
        result = _load_transliteration_map()
        for key in result.keys():
            assert isinstance(key, int)

    def test_load_transliteration_map_missing_file_returns_empty_dict(
        self, monkeypatch, tmp_path
    ):
        # Simulate a missing file by pointing to a non-existent path.
        import implementation

        def fake_open(*args, **kwargs):
            raise OSError("File not found")

        monkeypatch.setattr("builtins.open", fake_open)
        _load_transliteration_map.cache_clear()
        result = _load_transliteration_map()
        assert result == {}

    def test_load_transliteration_map_invalid_json_returns_empty_dict(
        self, monkeypatch
    ):
        import io

        def fake_open(*args, **kwargs):
            return io.StringIO("not valid json")

        monkeypatch.setattr("builtins.open", fake_open)
        _load_transliteration_map.cache_clear()
        result = _load_transliteration_map()
        assert result == {}