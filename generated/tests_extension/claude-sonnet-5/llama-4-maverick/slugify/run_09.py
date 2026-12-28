"""
Comprehensive pytest test suite for the `slugify` function.

The implementation is expected to be located in `implementation.py`
in the same directory as this test file. The implementation depends
on a `slugify_data.json` file being present in the working directory
at import time (it is loaded at module level via
`load_transliteration_data()`).

To make these tests self-contained and deterministic, we create a
minimal `slugify_data.json` fixture file before importing the module
under test, so tests do not depend on any pre-existing external file.
"""

import json
import os
import sys
import importlib
import builtins

import pytest


@pytest.fixture(scope="session", autouse=True)
def slugify_data_file(tmp_path_factory):
    """
    Ensure a valid slugify_data.json exists in the current working
    directory before the implementation module is imported, since the
    module loads this file at import time.
    """
    data = {
        # é -> e
        "233": "e",
        # 你 -> "Ni "
        "20320": "Ni ",
        # 好 -> "Hao "
        "22909": "Hao ",
        # 世 -> "Shi "
        "19990": "Shi ",
        # 界 -> "Jie "
        "30028": "Jie ",
    }

    original_cwd = os.getcwd()
    tmp_dir = tmp_path_factory.mktemp("slugify_env")
    data_file_path = tmp_dir / "slugify_data.json"

    with open(data_file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)

    os.chdir(tmp_dir)
    yield tmp_dir
    os.chdir(original_cwd)


@pytest.fixture(scope="session")
def slugify_module(slugify_data_file):
    """
    Import the implementation module after ensuring slugify_data.json
    is available in the working directory.
    """
    # Ensure the directory containing implementation.py is importable.
    test_dir = os.path.dirname(os.path.abspath(__file__))
    if test_dir not in sys.path:
        sys.path.insert(0, test_dir)

    if "implementation" in sys.modules:
        del sys.modules["implementation"]

    module = importlib.import_module("implementation")
    return module


@pytest.fixture
def slugify(slugify_module):
    return slugify_module.slugify


class TestBasicSlugify:
    def test_simple_sentence(self, slugify):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation_with_empty_separator(self, slugify):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self, slugify):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self, slugify):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self, slugify):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_true(self, slugify):
        assert slugify("FOO BAR") == "foo-bar"


class TestWhitespaceHandling:
    def test_leading_and_trailing_whitespace(self, slugify):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_internal_whitespace(self, slugify):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self, slugify):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self, slugify):
        assert slugify("     ") is None


class TestEmptyAndPunctuationOnlyInput:
    def test_empty_string_returns_none(self, slugify):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self, slugify):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self, slugify):
        assert slugify("@#$%^&*()") is None


class TestSeparatorOption:
    def test_custom_separator_underscore(self, slugify):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self, slugify):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator_joins_words(self, slugify):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_character_separator(self, slugify):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"


class TestLowercaseOption:
    def test_lowercase_true_default(self, slugify):
        assert slugify("Hello World") == "hello-world"

    def test_lowercase_false_preserves_case(self, slugify):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_with_mixed_case_words(self, slugify):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


class TestTruncateOption:
    def test_truncate_exact_fit(self, slugify):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_none_means_no_limit(self, slugify):
        assert slugify("Call me maybe", truncate=None) == "call-me-maybe"

    def test_truncate_large_value_no_effect(self, slugify):
        assert slugify("Call me maybe", truncate=1000) == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self, slugify):
        result = slugify("Call me maybe", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_may_eliminate_all_words(self, slugify):
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_does_not_break_words(self, slugify):
        result = slugify("foo bar baz", truncate=7)
        # Should include full words only, never partial words
        for word in result.split("-"):
            assert word in ("foo", "bar", "baz")


class TestIgnoreOption:
    def test_ignore_list_of_chars(self, slugify):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_of_chars(self, slugify):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_preserves_punctuation_char(self, slugify):
        result = slugify("hello@world", ignore=["@"])
        assert result == "hello@world"

    def test_ignore_none_default(self, slugify):
        result = slugify("hello@world")
        assert "@" not in result

    def test_ignore_empty_list(self, slugify):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_char_not_present_in_input(self, slugify):
        result = slugify("hello world", ignore=["#"])
        assert result == "hello-world"


class TestTransliteration:
    def test_accented_character_transliterated(self, slugify):
        # é -> e per fixture data
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self, slugify):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self, slugify):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliteration_with_lowercase_false(self, slugify):
        result = slugify("你好", lowercase=False)
        assert result.lower() == "ni-hao"


class TestTypeValidation:
    def test_non_string_input_raises_type_error(self, slugify):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self, slugify):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self, slugify):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

    def test_dict_input_raises_type_error(self, slugify):
        with pytest.raises(TypeError):
            slugify({"key": "value"})


class TestReturnTypeAndValues:
    def test_return_type_is_str_or_none(self, slugify):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_return_none_for_invalid_only_input(self, slugify):
        assert slugify("!!!") is None

    def test_slug_contains_only_alphanumeric_and_separator(self, slugify):
        result = slugify("Hello, World! 123")
        assert all(c.isalnum() or c == "-" for c in result)


class TestNumbersInInput:
    def test_numbers_preserved(self, slugify):
        assert slugify("Room 101") == "room-101"

    def test_only_numbers(self, slugify):
        assert slugify("12345") == "12345"

    def test_numbers_with_punctuation(self, slugify):
        assert slugify("Price: $100.50") == "price-10050"


class TestSingleWordInput:
    def test_single_word(self, slugify):
        assert slugify("Hello") == "hello"

    def test_single_word_with_punctuation(self, slugify):
        assert slugify("Hello!") == "hello"

    def test_single_character(self, slugify):
        assert slugify("A") == "a"


class TestSpecialCharacterHandling:
    def test_hyphens_in_input(self, slugify):
        result = slugify("well-known fact")
        assert result == "well-known-fact"

    def test_underscore_in_input(self, slugify):
        result = slugify("hello_world")
        # underscore is a word character (\w), likely preserved
        assert "hello" in result and "world" in result

    def test_multiple_punctuation_marks(self, slugify):
        assert slugify("Wait... what?!") == "wait-what"

    def test_ampersand_removed_by_default(self, slugify):
        result = slugify("Rock & Roll")
        assert "&" not in result
        assert result == "rock-roll"


class TestCombinedOptions:
    def test_separator_and_lowercase_combined(self, slugify):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_separator_and_truncate_combined(self, slugify):
        result = slugify("foo bar baz", separator="_", truncate=8)
        assert result == "foo_bar"

    def test_ignore_and_lowercase_false_combined(self, slugify):
        result = slugify("你好，世界", ignore=["你", "好"], lowercase=False)
        assert result == "你好-Shi-Jie"

    def test_ignore_and_separator_combined(self, slugify):
        result = slugify("hello@world foo", ignore=["@"], separator="_")
        assert result == "hello@world_foo"

    def test_all_options_combined(self, slugify):
        result = slugify(
            "Hello@World Foo Bar",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=["@"],
        )
        assert result is not None
        assert "@" in result
        assert result.startswith("Hello@World")


class TestIdempotency:
    def test_slugify_twice_yields_same_result(self, slugify):
        first = slugify("Hello, World!")
        second = slugify(first)
        assert first == second == "hello-world"


class TestUnicodeNormalization:
    def test_combining_accent_removed(self, slugify):
        # 'e' + combining acute accent (U+0301) normalizes similarly to é
        combined = "e\u0301"
        result = slugify(combined)
        assert result == "e"