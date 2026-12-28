"""
Comprehensive pytest test suite for the slugify implementation.

These tests assume that a file named 'slugify_data.json' exists in the
working directory containing at least the following mappings used by
the specification examples:

{
    "20320": "Ni ",
    "22909": "Hao ",
    "233": "e",
    "22909": "Hao ",
    "22990": "shi ",
    "30028": "jie "
}

The test suite creates its own slugify_data.json fixture file (if needed)
to ensure deterministic behavior, since the implementation reads this
file directly from the working directory at call time.
"""

import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json file exists in the current working directory
    with the mappings needed for the specification's examples and general
    Unicode transliteration testing. If a file already exists, it is backed
    up and restored after the test session to avoid clobbering real data.
    """
    filename = "slugify_data.json"
    backup_name = "slugify_data.json.bak_test"

    data = {
        "20320": "ni ",   # 你
        "22909": "hao ",  # 好
        "233": "e",       # é
        "20013": "zhong ",# 中
        "25991": "wen ",  # 文
        "22990": "shi ",  # 世 (approx mapping used for tests)
        "30028": "jie ",  # 界
    }

    file_existed = os.path.exists(filename)
    if file_existed:
        os.rename(filename, backup_name)

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f)

    yield

    os.remove(filename)
    if file_existed:
        os.rename(backup_name, filename)


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_and_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_numbers_and_letters(self):
        assert slugify("abc123") == "abc123"

    def test_symbols_removed(self):
        assert slugify("hello@world#2023") == "helloworld2023"


class TestSlugifySeparatorOption:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"


class TestSlugifyLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("HeLLo WoRLD", lowercase=False) == "HeLLo-WoRLD"


class TestSlugifyTruncateOption:
    def test_truncate_removes_words_that_dont_fit(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_large_value_no_effect(self):
        result = slugify("Call me maybe", truncate=100)
        assert result == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_characters(self):
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_exact_word_length(self):
        result = slugify("cat dog", truncate=3)
        assert result == "cat"

    def test_truncate_none_default_no_truncation(self):
        result = slugify("This is a long sentence for testing purposes")
        assert result == "this-is-a-long-sentence-for-testing-purposes"


class TestSlugifyIgnoreOption:
    def test_ignore_list_of_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_default(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_ignore_string_argument(self):
        # ignore can be a string containing characters to preserve
        result = slugify("a#b", ignore="#")
        assert result == "a#b"

    def test_ignore_characters_not_in_string_has_no_effect(self):
        result = slugify("Hello World", ignore=["@", "#"])
        assert result == "hello-world"


class TestSlugifyUnicodeTransliteration:
    def test_accented_character_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("Hello 你好")
        assert result == "hello-ni-hao"

    def test_unicode_normalization_applied(self):
        # Using combining accent (NFKD-decomposable) form
        combining_input = "e\u0301"  # e + combining acute accent = é
        result = slugify(combining_input)
        assert result == "e"


class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_return_none_type_check(self):
        result = slugify("")
        assert result is None
        assert not isinstance(result, str)


class TestSlugifyCombinedOptions:
    def test_all_options_combined(self):
        result = slugify(
            "  Héllo   WORLD  ",
            separator="_",
            lowercase=True,
            truncate=20,
        )
        assert result == "hello_world"

    def test_ignore_with_custom_separator(self):
        result = slugify("你好，世界", separator="_", ignore=["你", "好"])
        assert result == "你好_shi_jie"

    def test_truncate_with_lowercase_false(self):
        result = slugify("Call Me Maybe", truncate=10, lowercase=False)
        assert result == "Call-Me" or len(result) <= 10

    def test_ignore_and_lowercase_false(self):
        result = slugify("Hello#World", ignore=["#"], lowercase=False)
        assert result == "Hello#World"


class TestSlugifyIdempotency:
    def test_slugify_of_slug_returns_same_slug(self):
        first = slugify("Hello, World!")
        second = slugify(first)
        assert first == second

    def test_double_slugify_stable_with_options(self):
        first = slugify("Studly Caps Example", lowercase=False)
        second = slugify(first, lowercase=False)
        assert first == second


class TestSlugifyLongInput:
    def test_long_sentence_no_truncate(self):
        long_text = " ".join(["word"] * 50)
        result = slugify(long_text)
        expected = "-".join(["word"] * 50)
        assert result == expected

    def test_long_sentence_with_truncate(self):
        long_text = " ".join(["word"] * 50)
        result = slugify(long_text, truncate=20)
        assert len(result) <= 20
        assert result.startswith("word")