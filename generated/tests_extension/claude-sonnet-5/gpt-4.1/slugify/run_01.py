"""
Comprehensive pytest test suite for the slugify implementation.

This test module creates a minimal `slugify_data.json` file in the same
directory as the test file (and implementation) before running tests,
since the implementation loads this file relative to its own location.
"""

import json
import os
import sys
import pytest

# Ensure the directory containing this test file is on sys.path so that
# `implementation.py` can be imported directly.
TEST_DIR = os.path.dirname(os.path.abspath(__file__))
if TEST_DIR not in sys.path:
    sys.path.insert(0, TEST_DIR)


@pytest.fixture(scope="session", autouse=True)
def create_slugify_data_file():
    """
    Create a slugify_data.json file with sample transliteration mappings
    required by the implementation under test. This runs once per test
    session before any tests execute, and cleans up afterward if it
    created the file (won't delete pre-existing file left by user).
    """
    data_file_path = os.path.join(TEST_DIR, "slugify_data.json")

    # Sample transliteration map covering the codepoints used in tests.
    # Codepoints:
    #   233 -> 'é' => 'e'
    #   20320 -> '你' => 'Ni '
    #   22909 -> '好' => 'Hao '
    #   19990 -> '世' => 'Shi '
    #   30028 -> '界' => 'Jie '
    sample_map = {
        "233": "e",
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
    }

    file_existed_before = os.path.exists(data_file_path)
    original_content = None
    if file_existed_before:
        with open(data_file_path, "r", encoding="utf-8") as f:
            original_content = f.read()

    with open(data_file_path, "w", encoding="utf-8") as f:
        json.dump(sample_map, f)

    yield

    # Restore or remove the file after tests complete.
    if file_existed_before:
        with open(data_file_path, "w", encoding="utf-8") as f:
            f.write(original_content)
    else:
        if os.path.exists(data_file_path):
            os.remove(data_file_path)


# Import after fixture setup file creation logic is defined; the actual
# file creation happens at test time via the autouse fixture, but the
# import itself doesn't require the file to exist yet since slugify.py
# loads the file at import time. To handle this properly, we create the
# file immediately (at module import time) as well, ensuring the import
# below succeeds.
_bootstrap_data_file = os.path.join(TEST_DIR, "slugify_data.json")
_bootstrap_existed = os.path.exists(_bootstrap_data_file)
if not _bootstrap_existed:
    with open(_bootstrap_data_file, "w", encoding="utf-8") as _f:
        json.dump(
            {
                "233": "e",
                "20320": "Ni ",
                "22909": "Hao ",
                "19990": "Shi ",
                "30028": "Jie ",
            },
            _f,
        )

from implementation import slugify  # noqa: E402


class TestBasicSlugification:
    """Tests for basic, happy-path slug generation."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_casing_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_applied(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_multiple_words(self):
        assert slugify("The Quick Brown Fox") == "the-quick-brown-fox"

    def test_numbers_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"


class TestWhitespaceHandling:
    """Tests for whitespace cleanup behaviors."""

    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestEmptyAndInvalidInputs:
    """Tests for edge cases involving empty or invalid-only inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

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
    """Tests for the separator customization option."""

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multichar(self):
        assert slugify("Hello World", separator="--") == "hello--world"

    def test_empty_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")

    def test_non_string_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator=None)

    def test_separator_not_leading_or_trailing(self):
        result = slugify("  Hello World  ", separator="-")
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestLowercaseOption:
    """Tests for the lowercase configuration option."""

    def test_lowercase_default_true(self):
        assert slugify("MixedCase Words") == "mixedcase-words"

    def test_lowercase_explicit_true(self):
        assert slugify("MixedCase Words", lowercase=True) == "mixedcase-words"

    def test_lowercase_false_preserves_case(self):
        assert slugify("MixedCase Words", lowercase=False) == "MixedCase-Words"


class TestTruncateOption:
    """Tests for the truncate configuration option."""

    def test_truncate_does_not_break_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        # "call" -> length 4; exact fit for single word
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_very_small_value_may_return_none(self):
        # No single word fits in 1 character except potentially one-letter words
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_allows_short_word(self):
        # "a" fits in truncate=1
        result = slugify("a hello world", truncate=1)
        assert result == "a"

    def test_truncate_larger_than_slug_length_no_effect(self):
        assert slugify("hello world", truncate=100) == "hello-world"

    def test_truncate_zero_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_non_integer_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=3.5)

    def test_truncate_with_separator_length_considered(self):
        # separator length counts towards truncate budget
        result = slugify("ab cd ef", truncate=5, separator="-")
        # "ab" (2) + "-" (1) + "cd" (2) = 5 total, fits exactly
        assert result == "ab-cd"


class TestIgnoreOption:
    """Tests for the ignore configuration option."""

    def test_ignore_as_list_preserves_specific_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string_preserves_specific_chars(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_transliterates_everything(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_empty_list_behaves_like_none(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_preserves_punctuation_character(self):
        result = slugify("hello-world!", ignore=["!"])
        # '!' is preserved in output since it's in ignore set
        assert "!" in result


class TestUnicodeTransliteration:
    """Tests for transliteration of Unicode characters using slugify_data.json."""

    def test_accented_e_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_with_ignore(self):
        # é is normally decomposed and transliterated to 'e';
        # verify base behavior remains consistent even without ignoring it.
        result = slugify("résumé")
        assert result == "resume"


class TestMixedOptions:
    """Tests combining multiple options simultaneously."""

    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World Test", lowercase=False, separator="_")
        assert result == "Hello_World_Test"

    def test_truncate_with_lowercase_false(self):
        result = slugify("Call Me Maybe", truncate=10, lowercase=False)
        assert result == "Call-Me"

    def test_ignore_with_custom_separator(self):
        result = slugify("你好，世界", ignore=["你", "好"], separator="_")
        assert result == "你好_shi_jie"

    def test_ignore_with_truncate(self):
        result = slugify("你好，世界", ignore=["你", "好"], truncate=6)
        # "你好" (counts as 2 chars) + "-" + "shi" would exceed 6;
        # verify behavior doesn't break and returns a valid prefix or None
        assert result is None or isinstance(result, str)

    def test_all_options_combined(self):
        result = slugify(
            "  Héllo,   Wörld!!  ",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert isinstance(result, str)
        assert "_" in result or result.isalnum()


class TestReturnTypeConsistency:
    """Tests to ensure the function's return type matches specification."""

    def test_return_type_is_str_or_none(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_return_none_type_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_slug_contains_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert all(c in allowed for c in result)


class TestIdempotency:
    """Tests verifying that slugifying an already-slugified string is stable."""

    def test_slugify_twice_produces_same_result(self):
        first_pass = slugify("Hello, World!")
        second_pass = slugify(first_pass)
        assert first_pass == second_pass

    def test_slugify_idempotent_with_custom_separator(self):
        first_pass = slugify("Hello World", separator="_")
        second_pass = slugify(first_pass, separator="_")
        assert first_pass == second_pass


class TestSpecialCharacterHandling:
    """Additional tests for punctuation-heavy and special character inputs."""

    def test_underscore_in_input_removed_by_default(self):
        result = slugify("hello_world")
        # underscore is punctuation (category 'Pc'), removed by default
        assert result == "helloworld"

    def test_hyphen_in_input_treated_as_punctuation(self):
        result = slugify("well-known-fact")
        # existing hyphens are stripped (they're punctuation), words rejoin with separator
        assert result == "well-known-fact"

    def test_numbers_and_letters_mixed(self):
        result = slugify("abc123XYZ")
        assert result == "abc123xyz"

    def test_currency_symbols_removed(self):
        result = slugify("$100 million")
        assert result == "100-million"

    def test_emoji_removed(self):
        result = slugify("Hello 😀 World")
        assert result == "hello-world"