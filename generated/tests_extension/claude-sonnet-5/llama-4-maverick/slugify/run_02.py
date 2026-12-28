"""
Comprehensive pytest test suite for the slugify implementation.

This test module creates a temporary slugify_data.json fixture file
(if needed) and tests the public `slugify` function from implementation.py.
"""

import json
import os
import pytest

from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json file exists in the working directory
    since the implementation module loads it at import time.

    If it already exists (e.g., provided alongside implementation.py),
    leave it untouched. Otherwise, create a minimal version covering
    the examples used in the specification and restore/remove it after
    the test session.
    """
    filename = "slugify_data.json"
    file_existed = os.path.exists(filename)
    original_content = None

    if file_existed:
        with open(filename, "r", encoding="utf-8") as f:
            original_content = f.read()
    else:
        data = {
            "20320": "ni ",
            "22909": "hao ",
            "233": "e",
            "19990": "shi ",
            "30028": "jie ",
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f)

    yield

    if not file_existed:
        if os.path.exists(filename):
            os.remove(filename)
    else:
        if original_content is not None:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(original_content)


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestBasicSlugify:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar baz")
        assert result == "foo-bar-baz"

    def test_default_lowercase_true(self):
        result = slugify("FOO BAR")
        assert result == "foo-bar"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestWhitespaceHandling:
    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


# ---------------------------------------------------------------------------
# Empty / punctuation-only inputs
# ---------------------------------------------------------------------------

class TestEmptyAndPunctuationOnly:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        result = slugify("Hello World Foo", separator="__")
        assert result == "hello__world__foo"

    def test_empty_separator_joins_words(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_separator_with_special_regex_char(self):
        # Using '.' as separator - should be treated literally in output.
        result = slugify("Hello World", separator=".")
        assert result == "hello.world"


# ---------------------------------------------------------------------------
# Casing options
# ---------------------------------------------------------------------------

class TestCasingOptions:
    def test_lowercase_true_default(self):
        assert slugify("MixedCase Words") == "mixedcase-words"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("MixedCase Words", lowercase=False) == "MixedCase-Words"

    def test_lowercase_false_with_all_caps(self):
        assert slugify("ALL CAPS TEXT", lowercase=False) == "ALL-CAPS-TEXT"


# ---------------------------------------------------------------------------
# Truncation options
# ---------------------------------------------------------------------------

class TestTruncateOptions:
    def test_truncate_exact_word_boundary(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_larger_than_string(self):
        result = slugify("Hello World", truncate=100)
        assert result == "hello-world"

    def test_truncate_very_small_value_returns_none(self):
        # No single word fits within the truncate limit.
        result = slugify("Hello World", truncate=1)
        assert result is None

    def test_truncate_two_characters(self):
        result = slugify("Hello World", truncate=2)
        # No word length <=2 exists ("hello" and "world" both exceed 2)
        assert result is None

    def test_truncate_none_means_no_truncation(self):
        result = slugify("This is a long sentence for testing truncation")
        assert result == "this-is-a-long-sentence-for-testing-truncation"

    def test_truncate_fits_single_word(self):
        result = slugify("Hello World", truncate=5)
        assert result == "hello"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestIgnoreOption:
    def test_ignore_list_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_form(self):
        # ignore as a plain string should behave like list of chars
        result = slugify("a.b.c", ignore=".")
        assert "." in result

    def test_ignore_none_default(self):
        result = slugify("Hello, World!")
        assert "," not in result
        assert "!" not in result

    def test_ignore_preserves_punctuation_char(self):
        result = slugify("foo!bar", ignore=["!"])
        assert result == "foo!bar"

    def test_ignore_multiple_chars_as_list(self):
        result = slugify("a@b#c", ignore=["@", "#"])
        assert result == "a@b#c"


# ---------------------------------------------------------------------------
# Unicode transliteration
# ---------------------------------------------------------------------------

class TestUnicodeTransliteration:
    def test_chinese_transliteration(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character_transliteration(self):
        # é -> e per the sample lookup data in the spec
        result = slugify("café")
        assert result is not None
        assert "é" not in result

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliteration_with_ignore_preserves_specific_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你" in result
        assert "好" in result
        assert "shi" in result
        assert "jie" in result


# ---------------------------------------------------------------------------
# Output type / constraint checks
# ---------------------------------------------------------------------------

class TestOutputConstraints:
    def test_output_is_str_or_none(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_output_none_type(self):
        result = slugify("!!!")
        assert result is None

    def test_output_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result) <= allowed

    def test_output_with_custom_separator_constraint(self):
        result = slugify("Hello World Foo", separator="_")
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789_")
        assert set(result) <= allowed


# ---------------------------------------------------------------------------
# Numeric and alphanumeric inputs
# ---------------------------------------------------------------------------

class TestNumericInputs:
    def test_numbers_preserved(self):
        result = slugify("Room 101")
        assert result == "room-101"

    def test_all_numbers(self):
        result = slugify("12345")
        assert result == "12345"

    def test_alphanumeric_mixed(self):
        result = slugify("Item42 Version3")
        assert result == "item42-version3"


# ---------------------------------------------------------------------------
# Combination of options
# ---------------------------------------------------------------------------

class TestCombinedOptions:
    def test_lowercase_false_with_truncate(self):
        result = slugify("Hello Big World", lowercase=False, truncate=9)
        assert result == "Hello-Big"

    def test_separator_and_truncate_combo(self):
        result = slugify("one two three four", separator="_", truncate=7)
        assert result == "one_two"

    def test_ignore_and_lowercase_false(self):
        result = slugify("Foo!Bar", ignore=["!"], lowercase=False)
        assert result == "Foo!Bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! Testing 123",
            separator="_",
            lowercase=False,
            truncate=17,
        )
        assert result is not None
        assert " " not in result
        assert "," not in result
        assert "!" not in result


# ---------------------------------------------------------------------------
# Edge cases with special characters
# ---------------------------------------------------------------------------

class TestSpecialCharacterEdgeCases:
    def test_multiple_hyphens_collapsed_or_preserved(self):
        result = slugify("foo---bar")
        assert result is not None
        assert "foo" in result and "bar" in result

    def test_string_with_only_numbers_and_punctuation(self):
        result = slugify("123!!!456")
        assert result == "123456"

    def test_string_with_unicode_punctuation(self):
        result = slugify("你好，世界！")
        assert result == "ni-hao-shi-jie"

    def test_single_character_input(self):
        result = slugify("a")
        assert result == "a"

    def test_single_punctuation_character(self):
        result = slugify("!")
        assert result is None

    def test_input_with_underscores(self):
        result = slugify("foo_bar")
        # underscores are word characters (\w) - kept as-is per regex, not spaces
        assert result is not None

    def test_newline_only_input(self):
        result = slugify("\n\n\n")
        assert result is None


# ---------------------------------------------------------------------------
# Long/stress inputs
# ---------------------------------------------------------------------------

class TestLongInputs:
    def test_long_sentence(self):
        text = " ".join(["word"] * 50)
        result = slugify(text)
        assert result == "-".join(["word"] * 50)

    def test_long_sentence_with_truncate(self):
        text = " ".join(["word"] * 50)
        result = slugify(text, truncate=20)
        assert len(result) <= 20
        assert result is not None


# ---------------------------------------------------------------------------
# Idempotency / determinism checks
# ---------------------------------------------------------------------------

class TestDeterminism:
    def test_same_input_same_output(self):
        text = "Hello, World! Test 123"
        result1 = slugify(text)
        result2 = slugify(text)
        assert result1 == result2

    def test_slugify_result_is_stable_across_calls_with_options(self):
        text = "你好，世界"
        result1 = slugify(text, ignore=["你", "好"])
        result2 = slugify(text, ignore=["你", "好"])
        assert result1 == result2