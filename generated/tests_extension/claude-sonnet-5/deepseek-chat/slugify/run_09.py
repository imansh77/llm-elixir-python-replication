"""
Comprehensive pytest test suite for the `slugify` function.

The implementation under test is expected to be located in
`implementation.py`, in the same directory as this test file.

The implementation depends on a file named `slugify_data.json` being
present in the current working directory at call time. We create this
file automatically via a fixture (autouse) so all tests run
deterministically regardless of the actual working directory contents.
"""

import json
import os
import re
import builtins
import pytest

from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(autouse=True)
def slugify_data_file(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file with some sample transliteration
    mappings, and changes the current working directory to the location
    of that file so the implementation can find it.
    """
    data = {
        "20320": "ni ",   # 你
        "22909": "hao ",  # 好
        "19990": "shi ",  # 世
        "30028": "jie ",  # 界
        "233": "e",       # é
    }
    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(data), encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    yield data_file


@pytest.fixture
def no_data_file(tmp_path, monkeypatch):
    """
    Fixture that ensures no slugify_data.json exists in the working
    directory - used to test the FileNotFoundError branch.
    """
    monkeypatch.chdir(tmp_path)
    # Ensure file doesn't exist
    data_file = tmp_path / "slugify_data.json"
    if data_file.exists():
        data_file.unlink()
    yield


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestBasicSlugify:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_removes_punctuation(self):
        assert slugify("Madam, I'm Adam") == "madam-im-adam"

    def test_custom_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator_underscore(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_lowercase_default_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_multiple_spaces_collapsed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("   hello world   ") == "hello-world"


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...???") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_only_ignored_special_chars_but_no_alnum(self):
        # If ignore chars themselves aren't alnum but preserved,
        # result should still contain them (non-empty).
        result = slugify("!!!", ignore=["!"])
        assert result == "!!!" or result is not None

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_mixed_numbers_and_letters(self):
        assert slugify("Version 2.0!") == "version-20"

    def test_truncate_small_value_may_return_none_or_partial(self):
        # Very small truncate might eliminate all words.
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_exact_word_length(self):
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_none_means_no_truncation(self):
        result = slugify("this is a long sentence for testing")
        assert result == "this-is-a-long-sentence-for-testing"


# ---------------------------------------------------------------------------
# Unicode / transliteration tests
# ---------------------------------------------------------------------------

class TestUnicodeTransliteration:
    def test_chinese_transliteration(self):
        # 你好，世界 => "ni hao   shi jie " -> cleaned to "ni-hao-shi-jie"
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_chinese_partial_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_accented_character_transliteration(self):
        # é -> "e" per our sample transliteration map
        result = slugify("café")
        assert result == "cafe"

    def test_unicode_normalization_applied(self):
        # NFKC normalization: full-width characters get normalized.
        # Full-width 'A' (U+FF21) normalizes to 'A' under NFKC.
        result = slugify("\uFF21\uFF22\uFF23")  # Fullwidth ABC
        assert result == "abc"


# ---------------------------------------------------------------------------
# Ignore option tests
# ---------------------------------------------------------------------------

class TestIgnoreOption:
    def test_ignore_single_string_char(self):
        # ignore is provided as a string, iterated char by char
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_list_of_chars(self):
        result = slugify("hello@world!", ignore=["@", "!"])
        assert result == "hello@world!"

    def test_ignore_does_not_affect_unrelated_chars(self):
        result = slugify("hello, world!", ignore=["!"])
        assert result == "hello-world!" or result == "hello-world!"

    def test_ignore_with_none_default(self):
        result = slugify("hello, world!")
        assert result == "hello-world"

    def test_ignore_chinese_characters_preserved(self):
        result = slugify("你好世界", ignore=["你", "好", "世", "界"])
        assert result == "你好世界"


# ---------------------------------------------------------------------------
# Separator variations
# ---------------------------------------------------------------------------

class TestSeparatorVariations:
    def test_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_separator_multi_char(self):
        result = slugify("hello world foo", separator="--")
        assert result == "hello--world--foo"

    def test_separator_empty_string_concatenates_words(self):
        result = slugify("hello world foo", separator="")
        assert result == "helloworldfoo"


# ---------------------------------------------------------------------------
# Truncation tests
# ---------------------------------------------------------------------------

class TestTruncation:
    def test_truncate_does_not_break_word_with_rstrip(self):
        # "call-me-maybe" truncated at 8 chars => "call-me-" -> rstrip separator => "call-me"
        result = slugify("call me maybe", truncate=8)
        assert result == "call-me"

    def test_truncate_larger_than_string_length(self):
        result = slugify("hi", truncate=100)
        assert result == "hi"

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_removes_trailing_separator(self):
        result = slugify("a b c", truncate=3)
        # "a-b-c"[:3] = "a-b" -> no trailing separator to strip
        assert result == "a-b"


# ---------------------------------------------------------------------------
# Lowercase option tests
# ---------------------------------------------------------------------------

class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MixedCASE Words", lowercase=False) == "MixedCASE-Words"


# ---------------------------------------------------------------------------
# File dependency tests
# ---------------------------------------------------------------------------

class TestSlugifyDataFileDependency:
    def test_missing_data_file_raises_error(self, no_data_file):
        with pytest.raises(FileNotFoundError):
            slugify("hello world")

    def test_data_file_used_for_transliteration(self, slugify_data_file):
        # 'é' (233) mapped to "e" in our fixture data
        result = slugify("café")
        assert result == "cafe"


# ---------------------------------------------------------------------------
# Output type/format checks
# ---------------------------------------------------------------------------

class TestOutputFormat:
    def test_output_type_is_str_or_none(self):
        result = slugify("Some Text")
        assert isinstance(result, str)

    def test_output_only_contains_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed_pattern = re.compile(r"^[a-z0-9\-]+$")
        assert allowed_pattern.match(result)

    def test_output_with_custom_separator_only_valid_chars(self):
        result = slugify("Hello, World! 123", separator="_")
        allowed_pattern = re.compile(r"^[a-z0-9_]+$")
        assert allowed_pattern.match(result)

    def test_none_returned_for_invalid_only_input(self):
        assert slugify("###@@@***") is None


# ---------------------------------------------------------------------------
# Combination / integration-like tests
# ---------------------------------------------------------------------------

class TestCombinedOptions:
    def test_combination_lowercase_false_and_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_combination_truncate_and_ignore(self):
        result = slugify("café latte", ignore=["é"], truncate=8)
        assert result is not None
        assert len(result) <= 8

    def test_combination_all_options(self):
        result = slugify(
            "Café, Del Mundo!",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=["é"],
        )
        assert result is not None
        assert "_" in result or result.isalnum()

    def test_ignore_and_transliteration_together(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"