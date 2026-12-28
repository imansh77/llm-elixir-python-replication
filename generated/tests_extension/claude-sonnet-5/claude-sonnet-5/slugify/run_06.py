"""Pytest test suite for the slugify implementation.

Tests cover basic usage, options (separator, lowercase, truncate, ignore),
edge cases, error handling, and Unicode transliteration behavior.
"""

import json
import os
import pytest

from implementation import slugify, _load_transliteration_map


@pytest.fixture(autouse=True, scope="module")
def ensure_slugify_data_file():
    """Ensures slugify_data.json exists in the working directory for tests.

    If the file doesn't already exist (e.g., in CI), create a minimal
    version with entries needed for the Unicode test cases, then clean up
    afterward if we created it. If it already exists, leave it untouched.
    """
    data_path = os.path.join(os.getcwd(), "slugify_data.json")
    created = False

    minimal_data = {
        "20320": "ni ",
        "22909": "hao ",
        "19990": "shi ",
        "233": "e",
        "30028": "jie",
    }

    if not os.path.exists(data_path):
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(minimal_data, f)
        created = True

    # Clear lru_cache so tests pick up the correct data file.
    _load_transliteration_map.cache_clear()

    yield

    if created:
        os.remove(data_path)
    _load_transliteration_map.cache_clear()


class TestBasicSlugify:
    """Tests for basic, typical slugify usage."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        result = slugify("Madam, I'm Adam", separator="")
        assert result == "madamimadam"

    def test_preserves_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_multiple_spaces_collapsed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("   hello   ") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"

    def test_hyphens_in_input_become_separator(self):
        result = slugify("already-hyphenated-string")
        assert result == "already-hyphenated-string"


class TestSeparatorOption:
    """Tests for the `separator` option."""

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_character_separator(self):
        assert slugify("Hello World", separator="---") == "hello---world"

    def test_separator_with_truncate(self):
        result = slugify("one two three", separator="_", truncate=8)
        assert result == "one_two"


class TestLowercaseOption:
    """Tests for the `lowercase` option."""

    def test_lowercase_true_default(self):
        assert slugify("MiXeD CaSe") == "mixed-case"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("MiXeD CaSe", lowercase=False) == "MiXeD-CaSe"

    def test_lowercase_false_with_ignore_preserves_case_of_ignored_char(self):
        result = slugify("Foo Bar", lowercase=False, ignore=["B"])
        assert result == "Foo-Bar"


class TestTruncateOption:
    """Tests for the `truncate` option."""

    def test_truncate_exact_fit(self):
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_cuts_at_word_boundary(self):
        result = slugify("hello world foo", truncate=12)
        assert result == "hello-world"

    def test_truncate_very_small_value_returns_none(self):
        # "hello" doesn't fit within truncate=1, no words fit at all.
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_two_returns_none_if_no_short_words(self):
        result = slugify("hello world", truncate=2)
        assert result is None

    def test_truncate_fits_short_word(self):
        result = slugify("hi there", truncate=2)
        assert result == "hi"

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_none_no_truncation(self):
        result = slugify("a very long sentence with many words")
        assert result == "a-very-long-sentence-with-many-words"

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_non_int_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", truncate="10")


class TestIgnoreOption:
    """Tests for the `ignore` option."""

    def test_ignore_string_preserves_characters(self):
        result = slugify("Hello, World!", ignore=",!")
        # comma and exclamation preserved, but standard cleanup applies elsewhere
        assert result is not None
        assert "," in result or "!" in result or result == "hello,-world!"

    def test_ignore_list_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("Hello, World!")
        assert "," not in result

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_list_with_non_str_item_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=["a", 1])

    def test_ignore_tuple_supported(self):
        result = slugify("你好，世界", ignore=("你", "好"))
        assert result == "你好-shi-jie"

    def test_ignore_characters_not_removed_by_cleanup(self):
        result = slugify("test_underscore", ignore="_")
        assert result == "test_underscore"


class TestEdgeCases:
    """Tests for edge cases described in the specification."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...???") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_repeated_whitespace_cleanup(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result is not None
        assert all(c.isalnum() or c == "-" for c in result)

    def test_single_word(self):
        assert slugify("Python") == "python"

    def test_single_character(self):
        assert slugify("A") == "a"

    def test_numeric_string(self):
        assert slugify("12345") == "12345"

    def test_string_with_only_symbols_and_numbers(self):
        result = slugify("###123###")
        assert result == "123"

    def test_accented_characters(self):
        result = slugify("café")
        assert result is not None
        assert "é" not in result

    def test_unicode_normalization_diacritics(self):
        # e.g., "café" with combining acute accent (NFD form)
        text = "cafe\u0301"
        result = slugify(text)
        assert result is not None
        assert "\u0301" not in result


class TestInputValidation:
    """Tests for type validation and error handling."""

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

    def test_non_string_separator_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", separator=123)


class TestReturnType:
    """Tests to confirm output type contracts."""

    def test_returns_string_for_valid_input(self):
        result = slugify("valid input")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("???")
        assert result is None

    def test_output_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed)


class TestCombinedOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_and_custom_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_truncate_and_ignore_combined(self):
        result = slugify("foo_bar baz", ignore="_", truncate=7)
        assert result == "foo_bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! Testing 123",
            separator="_",
            lowercase=False,
            truncate=17,
        )
        assert result == "Hello_World_Test"

    def test_ignore_and_lowercase_true_case_of_ignored_preserved(self):
        result = slugify("Foo Bar", ignore="B", lowercase=True)
        assert result == "foo-Bar"