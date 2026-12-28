"""
Comprehensive pytest test suite for the slugify implementation.

The implementation is expected to be importable from `implementation.py`
in the same directory. It also depends on a `slugify_data.json` file
being present alongside it (as per specification); tests assume that
file exists with at least the mappings referenced in the specification
examples (e.g., codepoints for Chinese characters and accented letters).
"""
import pytest

from implementation import slugify


class TestBasicFunctionality:
    """Tests for basic slugify behavior with simple ASCII input."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_multiple_words(self):
        assert slugify("The Quick Brown Fox") == "the-quick-brown-fox"


class TestWhitespaceHandling:
    """Tests around whitespace cleanup behavior."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"


class TestPunctuationHandling:
    """Tests ensuring punctuation-only or punctuation-laden strings work."""

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_mixed_punctuation_and_words(self):
        assert slugify("Hello!!! World???") == "hello-world"

    def test_special_characters_stripped(self):
        assert slugify("C++ is great") == "c-is-great"

    def test_symbols_removed(self):
        assert slugify("100% Sure") == "100-sure"


class TestSeparatorOption:
    """Tests for the separator customization option."""

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_char_separator(self):
        assert slugify("Hello World Foo", separator="--") == "hello--world--foo"

    def test_separator_not_duplicated_from_multiple_spaces(self):
        assert slugify("Hello    World", separator="-") == "hello-world"


class TestLowercaseOption:
    """Tests for the lowercase toggle."""

    def test_lowercase_default_applies(self):
        assert slugify("MixedCASE Text") == "mixedcase-text"

    def test_lowercase_false_preserves_case(self):
        assert slugify("MixedCASE Text", lowercase=False) == "MixedCASE-Text"

    def test_lowercase_false_with_all_upper(self):
        assert slugify("ALL CAPS HERE", lowercase=False) == "ALL-CAPS-HERE"


class TestTruncateOption:
    """Tests for slug truncation behavior."""

    def test_truncate_exact_fit(self):
        result = slugify("call me maybe", truncate=13)
        assert result == "call-me-maybe"

    def test_truncate_cuts_last_word(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_very_small_value_may_return_none(self):
        # If no single word fits within truncate, result may be None
        result = slugify("elephant giraffe", truncate=1)
        assert result is None

    def test_truncate_two_chars(self):
        # "elephant" doesn't fit into 2 chars, so no words fit
        result = slugify("elephant giraffe", truncate=2)
        assert result is None

    def test_truncate_allows_first_short_word(self):
        result = slugify("a very long sentence here", truncate=1)
        assert result == "a"

    def test_truncate_invalid_type_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")

    def test_truncate_zero_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_none_means_no_truncation(self):
        long_text = "this is a fairly long sentence without truncation applied"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-without-truncation-applied"


class TestIgnoreOption:
    """Tests for character preservation via `ignore`."""

    def test_ignore_as_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_transliterates_all(self):
        result = slugify("你好")
        # Should be transliterated fully; exact text depends on data file,
        # but result should not contain the original Chinese chars.
        assert result is not None
        assert "你" not in result
        assert "好" not in result

    def test_ignore_preserves_special_char_in_output(self):
        # Suppose we ignore a punctuation-like char that would otherwise
        # be stripped; it should remain in output.
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_with_invalid_type_raises(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_empty_string_behaves_like_none(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"

    def test_ignore_empty_list_behaves_like_none(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"


class TestTransliteration:
    """Tests for Unicode transliteration using slugify_data.json."""

    def test_accented_character_transliterated(self):
        # é (codepoint 233) => 'e' per spec example
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliteration_with_uppercase_option(self):
        result = slugify("café", lowercase=False)
        # Result should still not contain accented char
        assert "é" not in result
        assert result.lower() == "cafe"


class TestTypeValidation:
    """Tests for input validation and type errors."""

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

    def test_empty_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator="")

    def test_non_string_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=123)

    def test_ignore_with_non_str_non_list_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore={"a": 1})


class TestNoneReturnCases:
    """Tests confirming None is returned when no valid slug can be made."""

    def test_only_symbols(self):
        assert slugify("@#$%^&*()") is None

    def test_only_whitespace_and_punctuation(self):
        assert slugify("   !!!   ???   ") is None

    def test_truncate_eliminates_all_words(self):
        assert slugify("longword anotherlongword", truncate=1) is None


class TestNumbers:
    """Tests to ensure numeric characters are preserved appropriately."""

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_alnum(self):
        assert slugify("Version 2.0 Release") == "version-20-release"


class TestIdempotency:
    """Ensure slugify applied twice yields the same result (idempotent)."""

    def test_double_slugify_is_stable(self):
        first = slugify("Hello, World!")
        second = slugify(first)
        assert first == second

    def test_double_slugify_with_options(self):
        first = slugify("Café München", separator="_")
        second = slugify(first, separator="_")
        assert first == second


class TestCombinedOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_with_truncate(self):
        result = slugify("Hello Big World", lowercase=False, truncate=9)
        assert result == "Hello-Big"

    def test_custom_separator_with_ignore(self):
        result = slugify("hello@world foo@bar", separator="_", ignore="@")
        assert result == "hello@world_foo@bar"

    def test_ignore_with_truncate(self):
        result = slugify("你好 world", ignore="你好", truncate=5)
        assert result == "你好"

    def test_all_options_together(self):
        result = slugify(
            "Café Del Mar",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result == "Cafe_Del_Mar"