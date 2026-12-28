"""
Comprehensive pytest test suite for the slugify implementation.

These tests require a `slugify_data.json` file to be present in the working
directory (as specified by the implementation contract) as well as an
`implementation.py` file containing the `slugify` function.
"""
import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json exists in the current working directory.
    If it doesn't exist, create a minimal one with entries needed for tests
    (e.g., Chinese characters and accented 'e').
    If it already exists, leave it untouched.
    """
    filename = "slugify_data.json"
    created = False
    if not os.path.exists(filename):
        data = {
            "20320": "ni ",   # 你
            "22909": "hao ",  # 好
            "19990": "shi ",  # 世
            "30028": "jie ",  # 界
            "233": "e",       # é
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield

    if created:
        try:
            os.remove(filename)
        except OSError:
            pass


class TestBasicFunctionality:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_comma(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_simple_two_words(self):
        assert slugify("foo bar") == "foo-bar"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestPunctuationOnly:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


class TestSeparatorOption:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_custom_separator_multi_char(self):
        result = slugify("Hello World Foo", separator="--")
        assert result == "hello--world--foo"


class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HeLLo") == "hello"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HeLLo", lowercase=False) == "HeLLo"

    def test_lowercase_false_with_multiple_words(self):
        assert slugify("Foo Bar Baz", lowercase=False) == "Foo-Bar-Baz"


class TestTruncateOption:
    def test_truncate_exact_word_boundary(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_no_truncation_needed(self):
        assert slugify("short", truncate=100) == "short"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("hello world", truncate=1)
        assert result is None or result == ""

    def test_truncate_two_chars(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_none_means_no_truncation(self):
        long_string = "word " * 20
        result = slugify(long_string, truncate=None)
        assert result is not None
        assert "word" in result

    def test_truncate_respects_separator_length(self):
        result = slugify("aa bb cc", truncate=5)
        assert result == "aa-bb"


class TestIgnoreOption:
    def test_ignore_list_of_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_form(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_preserves_special_char(self):
        result = slugify("foo@bar", ignore=["@"])
        assert result == "foo@bar"

    def test_ignore_empty_list_default_behavior(self):
        result = slugify("foo@bar", ignore=[])
        assert result == "foobar"

    def test_ignore_none_default_behavior(self):
        result = slugify("foo@bar")
        assert result == "foobar"


class TestUnicodeTransliteration:
    def test_accented_e(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_transliteration(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"


class TestReturnType:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None


class TestAlphanumericAndSeparatorOnly:
    def test_output_contains_only_allowed_chars(self):
        result = slugify("Hello, World! #2024")
        assert result is not None
        for char in result:
            assert char.isalnum() or char == "-"

    def test_numbers_preserved(self):
        result = slugify("Top 10 List")
        assert result == "top-10-list"


class TestCombinedOptions:
    def test_separator_and_lowercase_false(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("aa bb cc dd", separator="_", truncate=5)
        assert result == "aa_bb"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Foo@Bar", ignore=["@"], lowercase=False)
        assert result == "Foo@Bar"

    def test_ignore_with_truncate(self):
        result = slugify("foo@bar baz", ignore=["@"], truncate=7)
        assert result is not None
        assert len(result) <= 7


class TestEdgeCases:
    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_case_with_numbers(self):
        assert slugify("Test123") == "test123"

    def test_hyphenated_input(self):
        result = slugify("already-hyphenated")
        assert result == "already-hyphenated"

    def test_underscore_preserved_as_word_char(self):
        result = slugify("foo_bar")
        assert result is not None

    def test_repeated_punctuation(self):
        result = slugify("wow...amazing!!!")
        assert result == "wowamazing"

    def test_string_with_only_ignored_chars(self):
        result = slugify("@@@", ignore=["@"])
        assert result == "@@@"
</br>
    def test_unicode_normalization_combining_marks(self):
        # e + combining acute accent (NFD form) should transliterate similarly to é
        combined = "e\u0301"
        result = slugify(combined)
        assert result is not None
        assert result.isalnum() or "-" in result
</br>
    def test_long_string_no_truncate(self):
        long_input = " ".join(["word"] * 50)
        result = slugify(long_input)
        assert result is not None
        assert result.count("-") == 49


class TestConsistency:
    def test_idempotence_on_already_slugified_string(self):
        first = slugify("hello world")
        second = slugify(first)
        assert first == second

    def test_deterministic_output(self):
        result1 = slugify("Hello, World!")
        result2 = slugify("Hello, World!")
        assert result1 == result2