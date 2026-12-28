"""
Comprehensive pytest test suite for the slugify implementation.

The implementation depends on a "slugify_data.json" file being present
in the working directory. This test module creates a fixture JSON file
in the current working directory before tests run (and cleans it up
afterward) unless one already exists, in which case it backs it up
and restores it.
"""

import json
import os
import shutil
import pytest

from implementation import slugify

SLUGIFY_DATA_FILENAME = "slugify_data.json"

# Minimal transliteration data covering the examples in the spec.
SAMPLE_TRANSLITERATION_DATA = {
    "20320": "ni",      # 你
    "22909": "hao",     # 好
    "231": "shi",       # placeholder, not actually used below except structure
    "19990": "shi",     # 世
    "30028": "jie",     # 界
    "233": "e",         # é
}


@pytest.fixture(scope="session", autouse=True)
def slugify_data_file():
    """
    Ensure a slugify_data.json file exists in the working directory
    for the duration of the test session. If one already exists,
    back it up and restore it after tests complete.
    """
    backup_path = None
    existed_before = os.path.exists(SLUGIFY_DATA_FILENAME)

    if existed_before:
        backup_path = SLUGIFY_DATA_FILENAME + ".bak_test"
        shutil.copy(SLUGIFY_DATA_FILENAME, backup_path)

    with open(SLUGIFY_DATA_FILENAME, "w", encoding="utf-8") as f:
        json.dump(SAMPLE_TRANSLITERATION_DATA, f)

    yield

    if existed_before and backup_path:
        shutil.move(backup_path, SLUGIFY_DATA_FILENAME)
    else:
        if os.path.exists(SLUGIFY_DATA_FILENAME):
            os.remove(SLUGIFY_DATA_FILENAME)


class TestSlugifyBasic:
    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_comma_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_applied(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_basic_two_word_slug(self):
        assert slugify("Call me maybe") == "call-me-maybe"


class TestSlugifyWhitespace:
    def test_leading_and_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"


class TestSlugifyEmptyAndInvalid:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...???") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multiple_separators_collapsed(self):
        # Multiple consecutive spaces/punctuation shouldn't yield repeated separators
        result = slugify("foo   ---   bar")
        assert result == "foo-bar"

    def test_separator_not_duplicated_with_default(self):
        assert slugify("foo bar baz") == "foo-bar-baz"


class TestSlugifyTruncate:
    def test_truncate_removes_word_that_does_not_fit(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        # "call" has length 4; ensure boundary behaves sanely
        result = slugify("call", truncate=4)
        assert result == "call"

    def test_truncate_very_small_value_returns_none_or_empty(self):
        result = slugify("Call me maybe", truncate=1)
        # No single word fits within truncate=1 except potentially empty
        assert result is None or result == ""

    def test_truncate_two_value(self):
        result = slugify("Call me maybe", truncate=2)
        # "me" has length 2, "call" doesn't fit as first word (len 4)
        # Depending on ordering logic, the first word tried is "call" which is too long
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string_length(self):
        assert slugify("Hello World", truncate=100) == "hello-world"

    def test_truncate_with_custom_separator(self):
        result = slugify("Hello World Foo", separator="_", truncate=11)
        assert result == "hello_world"


class TestSlugifyLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MiXeD CaSe TeXt", lowercase=False) == "MiXeD-CaSe-TeXt"


class TestSlugifyIgnoreOption:
    def test_ignore_list_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_preserves_character(self):
        # When ignore is passed as a string, each char in that string is ignored
        result = slugify("a@b", ignore="@")
        assert result == "a@b"

    def test_ignore_empty_list_default_behavior(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"

    def test_ignore_characters_not_present_in_input(self):
        result = slugify("Hello World", ignore=["@", "#"])
        assert result == "hello-world"


class TestSlugifyTransliteration:
    def test_accented_character_transliterated(self):
        # é -> e according to sample data
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated_without_ignore(self):
        result = slugify("你好")
        assert result == "nihao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "nihao-shijie"


class TestSlugifyEdgeCases:
    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123XYZ") == "abc123xyz"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character(self):
        assert slugify(".") is None

    def test_unicode_normalization_combining_characters(self):
        # e + combining acute accent (NFKD decomposes é into e + combining mark)
        combining_e_acute = "e\u0301"
        result = slugify(combining_e_acute)
        assert result == "e"

    def test_string_with_only_ignored_chars(self):
        result = slugify("@@@", ignore=["@"])
        assert result == "@@@"

    def test_hyphen_in_input_treated_as_punctuation(self):
        result = slugify("well-known fact")
        assert result == "well-known-fact"

    def test_underscore_removed_by_default(self):
        result = slugify("foo_bar")
        # underscore is not alphanumeric, should be removed unless separator or ignored
        assert result == "foobar"


class TestSlugifyReturnType:
    def test_returns_string_for_valid_input(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_type_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_return_value_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        allowed_chars = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed_chars)


class TestSlugifyOptionCombinations:
    def test_combined_lowercase_false_and_custom_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_combined_truncate_and_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=7)
        assert result == "one_two"

    def test_combined_ignore_and_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"

    def test_combined_all_options(self):
        result = slugify(
            "Hello, World! 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result == "Hello_World_123"