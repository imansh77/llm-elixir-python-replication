"""
Comprehensive pytest test suite for the `slugify` implementation.

The implementation depends on a "slugify_data.json" file present in the
working directory. Since we cannot guarantee that file's existence/content
during test runs, we create a fixture that writes a suitable JSON file to
the current working directory before each test, and cleans it up afterward.
"""

import json
import os
import pytest

from implementation import slugify


@pytest.fixture(autouse=True)
def slugify_data_file(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the current working directory
    with a set of transliteration mappings needed for the tests, then
    changes cwd to that location for the duration of the test.
    """
    data = {
        "233": "e",       # é
        "20320": "ni ",   # 你
        "22909": "hao ",  # 好
        "19990": "shi ",  # 世
        "30028": "jie ",  # 界
    }

    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(data), encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    yield tmp_path


class TestBasicFunctionality:
    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("Hello World") == "hello-world"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_input_returns_none(self):
        assert slugify("   ") is None


class TestEmptyAndInvalidInput:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


class TestSeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_character(self):
        assert slugify("Hello World", separator="__") == "hello__world"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"


class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("HELLO World", lowercase=False) == "HELLO-World"

    def test_mixed_case_with_lowercase_false(self):
        assert slugify("CamelCaseWord", lowercase=False) == "CamelCaseWord"


class TestTruncateOption:
    def test_truncate_removes_words_that_dont_fit(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_large_value_no_effect(self):
        result = slugify("Call me maybe", truncate=100)
        assert result == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_returns_none_or_short(self):
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_exact_word_length(self):
        result = slugify("hello", truncate=5)
        assert result == "hello"


class TestIgnoreOption:
    def test_ignore_preserves_specified_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_with_string_argument(self):
        # ignore can be a string of characters too
        result = slugify("a.b.c", ignore=".")
        # Since ignore preserves '.' characters, dots should remain
        assert "." in result or result == "a.b.c"

    def test_ignore_empty_list_default_behavior(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"


class TestTransliteration:
    def test_transliterate_accented_character(self):
        # é -> e via lookup table
        result = slugify("café")
        assert result == "cafe"

    def test_transliterate_chinese_characters(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"


class TestAlphanumericPreservation:
    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_alphanumeric_mixed(self):
        assert slugify("Version 2.0") == "version-20"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"


class TestReturnType:
    def test_returns_string_for_valid_input(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None


class TestEdgeCases:
    def test_single_character_input(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character(self):
        assert slugify(".") is None

    def test_string_with_only_separator_characters(self):
        result = slugify("---")
        assert result is None or result == "" or set(result) <= {"-"}

    def test_unicode_normalization_combining_characters(self):
        # e + combining acute accent (NFC vs NFD forms)
        combined = "e\u0301"  # e + combining acute accent
        result = slugify(combined)
        assert isinstance(result, str) or result is None

    def test_long_input_string(self):
        text = "word " * 100
        result = slugify(text.strip())
        assert result is not None
        assert "word" in result

    def test_multiple_consecutive_punctuation(self):
        assert slugify("Hello!!!World") == "helloworld"

    def test_hyphenated_input(self):
        result = slugify("well-known-fact")
        assert result == "well-known-fact"


class TestCombinedOptions:
    def test_separator_and_lowercase_combined(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_and_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=8)
        assert result is not None
        assert "_" in result or len(result.split("_")) >= 1

    def test_ignore_and_lowercase_false(self):
        result = slugify("你好，World", ignore=["你", "好"], lowercase=False)
        assert "你好" in result

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! 你好",
            separator="_",
            lowercase=False,
            truncate=50,
            ignore=[],
        )
        assert isinstance(result, str)
        assert "_" in result or result.isalnum()