"""
Comprehensive pytest test cases for the slugify implementation.

These tests assume:
1. The implementation is located in 'implementation.py' in the same directory.
2. A 'slugify_data.json' file exists in the working directory, as required
   by the implementation's module-level loading logic.
"""

import json
import os
import pytest


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json file exists in the working directory
    before importing the implementation, since the implementation loads
    it at import time.
    """
    filename = "slugify_data.json"
    data = {
        "233": "e",       # é
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "19990": "Shi ",  # 世
        "30028": "Jie ",  # 界
    }

    file_existed = os.path.exists(filename)
    original_content = None

    if file_existed:
        with open(filename, "r", encoding="utf-8") as f:
            original_content = f.read()

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f)

    yield

    if file_existed and original_content is not None:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(original_content)
    else:
        if os.path.exists(filename):
            os.remove(filename)


@pytest.fixture
def slugify_func():
    from implementation import slugify
    return slugify


class TestBasicSlugify:
    def test_simple_sentence(self, slugify_func):
        assert slugify_func("Hello, World!") == "hello-world"

    def test_custom_separator_empty(self, slugify_func):
        assert slugify_func("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self, slugify_func):
        assert slugify_func("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self, slugify_func):
        assert slugify_func("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self, slugify_func):
        assert slugify_func("HELLO WORLD") == "hello-world"

    def test_default_separator_is_dash(self, slugify_func):
        result = slugify_func("foo bar baz")
        assert result == "foo-bar-baz"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self, slugify_func):
        assert slugify_func("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self, slugify_func):
        assert slugify_func("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self, slugify_func):
        assert slugify_func("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self, slugify_func):
        assert slugify_func("     ") is None


class TestEmptyAndInvalidInput:
    def test_empty_string_returns_none(self, slugify_func):
        assert slugify_func("") is None

    def test_punctuation_only_returns_none(self, slugify_func):
        assert slugify_func("!!!???...") is None

    def test_non_string_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(12345)

    def test_none_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(None)

    def test_list_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(["hello"])


class TestPunctuationRemoval:
    def test_removes_commas_and_exclamation(self, slugify_func):
        assert slugify_func("Hello, World!") == "hello-world"

    def test_removes_apostrophes(self, slugify_func):
        assert slugify_func("It's a test") == "its-a-test"

    def test_removes_multiple_punctuation_marks(self, slugify_func):
        assert slugify_func("Wow!!! Really??") == "wow-really"

    def test_removes_special_symbols(self, slugify_func):
        assert slugify_func("price: $100 @ store#1") == "price-100-store1"


class TestSeparatorOptions:
    def test_underscore_separator(self, slugify_func):
        assert slugify_func("Hello World", separator="_") == "hello_world"

    def test_dot_separator(self, slugify_func):
        assert slugify_func("Hello World", separator=".") == "hello.world"

    def test_empty_separator_joins_words(self, slugify_func):
        assert slugify_func("Hello World", separator="") == "helloworld"

    def test_multi_char_separator(self, slugify_func):
        result = slugify_func("Hello World Foo", separator="--")
        assert result == "hello--world--foo"


class TestLowercaseOption:
    def test_lowercase_true_default(self, slugify_func):
        assert slugify_func("MixedCASE Text") == "mixedcase-text"

    def test_lowercase_false_preserves_case(self, slugify_func):
        assert slugify_func("MixedCASE Text", lowercase=False) == "MixedCASE-Text"

    def test_lowercase_false_with_all_caps(self, slugify_func):
        assert slugify_func("ALL CAPS HERE", lowercase=False) == "ALL-CAPS-HERE"


class TestTruncateOption:
    def test_truncate_removes_trailing_words(self, slugify_func):
        assert slugify_func("Call me maybe", truncate=10) == "call-me"

    def test_truncate_none_no_effect(self, slugify_func):
        assert slugify_func("Call me maybe", truncate=None) == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none(self, slugify_func):
        result = slugify_func("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_small_value_2(self, slugify_func):
        result = slugify_func("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_exact_length_fits(self, slugify_func):
        # "hello" has length 5; truncate=5 should allow exactly that word
        result = slugify_func("hello world", truncate=5)
        assert result == "hello"

    def test_truncate_large_value_no_effect(self, slugify_func):
        result = slugify_func("short text", truncate=1000)
        assert result == "short-text"


class TestIgnoreOption:
    def test_ignore_string_preserves_characters(self, slugify_func):
        result = slugify_func("Hello! World?", ignore="!?")
        # ! and ? preserved, but likely not standard alnum tests should still work
        assert "!" in result or "?" in result or result == "hello-world"

    def test_ignore_list_preserves_unicode_chars(self, slugify_func):
        result = slugify_func("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default_behavior(self, slugify_func):
        result = slugify_func("Hello World", ignore=None)
        assert result == "hello-world"

    def test_ignore_empty_list(self, slugify_func):
        result = slugify_func("Hello World", ignore=[])
        assert result == "hello-world"

    def test_ignore_empty_string(self, slugify_func):
        result = slugify_func("Hello World", ignore="")
        assert result == "hello-world"


class TestUnicodeTransliteration:
    def test_chinese_transliteration(self, slugify_func):
        result = slugify_func("你好")
        assert result == "ni-hao"

    def test_accented_character_transliteration(self, slugify_func):
        result = slugify_func("café")
        assert result == "cafe"

    def test_mixed_language_transliteration(self, slugify_func):
        result = slugify_func("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliteration_with_ignore_partial(self, slugify_func):
        result = slugify_func("你好，世界", ignore=["你"])
        assert "你" in result
        assert "hao" in result


class TestCombinedOptions:
    def test_lowercase_false_with_custom_separator(self, slugify_func):
        result = slugify_func("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self, slugify_func):
        result = slugify_func("one two three four", separator="_", truncate=8)
        assert result is not None
        assert "_" in result or result.isalnum()
        assert len(result) <= 8

    def test_ignore_with_lowercase_false(self, slugify_func):
        result = slugify_func("Hello! World", ignore="!", lowercase=False)
        assert "Hello" in result or "hello" in result.lower()

    def test_all_options_combined(self, slugify_func):
        result = slugify_func(
            "Hello, World! Test",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result


class TestSpecialCharacterEdgeCases:
    def test_numbers_preserved(self, slugify_func):
        assert slugify_func("Test123") == "test123"

    def test_mixed_numbers_and_letters(self, slugify_func):
        assert slugify_func("Room 42B") == "room-42b"

    def test_only_numbers(self, slugify_func):
        assert slugify_func("12345") == "12345"

    def test_hyphenated_words(self, slugify_func):
        result = slugify_func("well-known fact")
        assert result is not None
        assert "well" in result and "known" in result

    def test_underscore_in_input(self, slugify_func):
        result = slugify_func("foo_bar baz")
        assert result is not None


class TestReturnTypeConsistency:
    def test_returns_str_or_none(self, slugify_func):
        result = slugify_func("Hello World")
        assert isinstance(result, str)

    def test_none_type_on_invalid_input(self, slugify_func):
        result = slugify_func("!!!")
        assert result is None

    def test_valid_input_never_raises(self, slugify_func):
        try:
            slugify_func("Some valid text 123")
        except Exception as e:
            pytest.fail(f"slugify raised an unexpected exception: {e}")