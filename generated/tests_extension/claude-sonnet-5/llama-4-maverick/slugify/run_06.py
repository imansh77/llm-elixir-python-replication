"""
Test suite for the slugify function.

These tests assume the implementation is in a file named 'implementation.py'
in the same directory, and that a valid 'slugify_data.json' file exists in
the working directory as required by the implementation.
"""
import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure that a slugify_data.json file exists in the working directory,
    since the implementation loads it at import time. If it already exists,
    leave it untouched. If not, create a minimal one covering the test cases.
    """
    filename = "slugify_data.json"
    created = False
    if not os.path.exists(filename):
        # Minimal transliteration data covering test cases used below.
        data = {
            "233": "e",       # é
            "20320": "ni ",   # 你
            "22909": "hao ",  # 好
            "19990": "shi ",  # 世
            "30028": "jie",   # 界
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


class TestSlugifyBasic:
    def test_simple_sentence(self):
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


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_single_word_no_whitespace(self):
        assert slugify("hello") == "hello"


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_only_punctuation_returns_none(self):
        assert slugify("!!!???...") is None

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None

    def test_only_symbols_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123def456") == "abc123def456"


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        result = slugify("Hello World Again", separator="--")
        assert result == "hello--world--again"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"


class TestSlugifyLowercaseOption:
    def test_lowercase_default_applies(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_mixed_case_words(self):
        assert slugify("CamelCase Words", lowercase=False) == "CamelCase-Words"


class TestSlugifyTruncateOption:
    def test_truncate_exact_fit(self):
        result = slugify("call me", truncate=7)
        assert result == "call-me"

    def test_truncate_smaller_than_first_word(self):
        # First word "call" (4 chars) doesn't fit in truncate=2
        result = slugify("call me maybe", truncate=2)
        assert result is None or result == ""

    def test_truncate_value_one(self):
        result = slugify("call me maybe", truncate=1)
        assert result is None or result == ""

    def test_truncate_none_no_effect(self):
        result = slugify("call me maybe", truncate=None)
        assert result == "call-me-maybe"

    def test_truncate_large_value_no_effect(self):
        result = slugify("call me maybe", truncate=1000)
        assert result == "call-me-maybe"

    def test_truncate_drops_word_that_does_not_fit(self):
        # "hello" (5) + separator(1) + "world" (5) = 11 total length
        # truncate=8 should fit "hello" only
        result = slugify("hello world", truncate=8)
        assert result == "hello"


class TestSlugifyIgnoreOption:
    def test_ignore_list_of_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_of_chars(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_ignore_preserves_special_symbol(self):
        result = slugify("Price: $5", ignore=["$"])
        assert "$" in result

    def test_ignore_empty_list(self):
        result = slugify("Hello World", ignore=[])
        assert result == "hello-world"


class TestSlugifyUnicodeTransliteration:
    def test_accented_character(self):
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_chinese_only_input(self):
        result = slugify("你好")
        assert result == "ni-hao"


class TestSlugifyReturnType:
    def test_return_type_is_str_or_none(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_return_none_type_explicit(self):
        result = slugify("!!!")
        assert result is None


class TestSlugifyCombinedOptions:
    def test_combined_truncate_and_separator(self):
        result = slugify("Hello World Again", separator="_", truncate=11)
        assert result == "hello_world"

    def test_combined_lowercase_false_and_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_combined_ignore_and_lowercase_false(self):
        result = slugify("Hello $World", ignore=["$"], lowercase=False)
        assert "$" in result
        assert result[0] == "H"

    def test_combined_all_options(self):
        result = slugify(
            "Hello, World! Testing 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert isinstance(result, str)
        assert "_" in result or result.isalnum()


class TestSlugifyPunctuationRemoval:
    def test_removes_commas(self):
        assert slugify("one, two, three") == "one-two-three"

    def test_removes_exclamation(self):
        assert slugify("Wow!") == "wow"

    def test_removes_question_mark(self):
        assert slugify("Really?") == "really"

    def test_removes_parentheses(self):
        assert slugify("Hello (World)") == "hello-world"

    def test_removes_colon_and_semicolon(self):
        assert slugify("Note: this; that") == "note-this-that"

    def test_removes_quotes(self):
        assert slugify('He said "hi"') == "he-said-hi"


class TestSlugifyHyphenHandling:
    def test_input_with_existing_hyphens(self):
        result = slugify("already-hyphenated-text")
        assert result == "already-hyphenated-text"

    def test_input_with_hyphens_and_spaces(self):
        result = slugify("multi - word - text")
        assert "multi" in result and "word" in result and "text" in result