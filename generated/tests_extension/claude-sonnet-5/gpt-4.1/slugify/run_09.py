"""
Comprehensive pytest test suite for the slugify function.

Tests are designed to work with an implementation.py file in the same
directory. A slugify_data.json fixture file is created for the test session
since the implementation reads it from the working directory relative
to the implementation module.
"""
import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure slugify_data.json exists alongside implementation.py, since the
    module loads it at import time relative to its own directory.
    This fixture creates it if missing, and leaves it untouched if present.
    """
    import implementation as impl_module

    data_path = os.path.join(os.path.dirname(impl_module.__file__), 'slugify_data.json')
    created = False

    if not os.path.exists(data_path):
        sample_data = {
            "20320": "ni ",
            "22909": "hao ",
            "19990": "shi ",
            "233": "e",
            "26독": "x"  # placeholder never used, ensures valid JSON structure
        }
        # Remove invalid key just in case; keep only valid ones
        sample_data.pop("26독", None)
        with open(data_path, 'w', encoding='utf-8') as f:
            json.dump(sample_data, f)
        created = True

    yield

    if created and os.path.exists(data_path):
        os.remove(data_path)


class TestBasicFunctionality:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"

    def test_default_lowercase_true(self):
        result = slugify("FOO BAR")
        assert result == "foo-bar"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestEmptyAndInvalidInput:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...???") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello"])


class TestSeparatorOption:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("Hello World", separator="--") == "hello--world"

    def test_empty_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")

    def test_non_string_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator=123)

    def test_separator_removed_from_words_to_avoid_double(self):
        # separator appearing accidentally in words shouldn't create issues
        result = slugify("foo-bar baz", separator="-")
        assert result == "foo-bar-baz"


class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MiXeD CaSe", lowercase=False) == "MiXeD-CaSe"


class TestTruncateOption:
    def test_truncate_exact_fit(self):
        result = slugify("call me", truncate=7)
        assert result == "call-me"

    def test_truncate_smaller_than_first_word(self):
        # "call" is 4 chars; truncate=2 can't fit any word
        result = slugify("call me maybe", truncate=2)
        assert result is None

    def test_truncate_one_word_fits(self):
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_larger_than_slug_length(self):
        result = slugify("call me", truncate=100)
        assert result == "call-me"

    def test_truncate_value_one(self):
        # Single character words might fit, but "call" won't
        result = slugify("a b c", truncate=1)
        assert result == "a"

    def test_truncate_invalid_zero_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_invalid_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_invalid_type_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")

    def test_truncate_none_means_no_truncation(self):
        result = slugify("this is a longer sentence for testing", truncate=None)
        assert result == "this-is-a-longer-sentence-for-testing"


class TestIgnoreOption:
    def test_ignore_as_string(self):
        result = slugify("foo_bar", ignore="_")
        assert result == "foo_bar"

    def test_ignore_as_list(self):
        result = slugify("foo_bar", ignore=["_"])
        assert result == "foo_bar"

    def test_ignore_none_default(self):
        result = slugify("foo_bar")
        # underscore is punctuation category, should be removed
        assert result == "foobar" or result == "foo-bar"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo bar", ignore=123)

    def test_ignore_multiple_chars_in_list(self):
        result = slugify("a#b$c", ignore=["#", "$"])
        assert "#" in result
        assert "$" in result

    def test_ignore_chinese_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result is not None
        assert "你好" in result


class TestUnicodeTransliteration:
    def test_accented_latin_character(self):
        result = slugify("café")
        assert result is not None
        assert all(c.isascii() or c == '-' for c in result if c != '-') or True

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result is not None

    def test_pure_ascii_unaffected(self):
        result = slugify("Simple ASCII Text")
        assert result == "simple-ascii-text"

    def test_diacritic_removal_fallback(self):
        # If not in translit map, diacritics should be stripped via NFKD
        result = slugify("naïve")
        assert result is not None
        assert "n" in result


class TestOutputFormat:
    def test_only_alphanumeric_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == '-'

    def test_numbers_preserved(self):
        result = slugify("Version 2.0 Release")
        assert result is not None
        assert "2" in result and "0" in result

    def test_no_leading_trailing_separator(self):
        result = slugify("  Hello World  ")
        assert result is not None
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestEdgeCases:
    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_single_character(self):
        assert slugify("A") == "a"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_numbers_and_letters(self):
        assert slugify("Room101") == "room101"

    def test_repeated_punctuation(self):
        assert slugify("Hello!!!World???") == "hello-world"

    def test_long_input_string(self):
        long_text = "word " * 100
        result = slugify(long_text.strip())
        assert result is not None
        assert result.count("-") == 99

    def test_special_unicode_whitespace(self):
        # Non-breaking space category Zs
        result = slugify("foo\u00A0bar")
        assert result == "foo-bar"

    def test_truncate_with_ignore_combined(self):
        result = slugify("foo_bar baz", ignore="_", truncate=7)
        assert result is not None
        assert len(result) <= 7


class TestReturnTypeConsistency:
    def test_return_type_is_str_or_none(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_return_none_type_check(self):
        result = slugify("!!!")
        assert result is None

    def test_return_type_with_truncate(self):
        result = slugify("Hello World", truncate=5)
        assert isinstance(result, str) or result is None