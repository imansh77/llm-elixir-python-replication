"""
Comprehensive pytest test suite for the slugify function.

This test module assumes:
1. The implementation is available in 'implementation.py' in the same directory.
2. A valid 'slugify_data.json' file exists in the working directory,
   containing at least the following mappings (as per the specification example):
       {
           "20320": "Ni ",
           "22909": "Hao ",
           "233": "e"
       }
   If additional characters are used in tests, corresponding entries should
   exist in slugify_data.json, or those tests will rely on Unicode category
   fallback behavior in the implementation.
"""

import os
import json
import pytest

from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure that slugify_data.json exists in the working directory used by
    the implementation. If it already exists (e.g., provided by the repo),
    leave it untouched. Otherwise, skip creation as the implementation
    is expected to ship with its own data file.
    """
    # This fixture does not create the file; it simply verifies presence.
    # If the file is missing, tests relying on transliteration might fail,
    # but this is expected to be provided alongside the implementation.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "slugify_data.json")
    assert os.path.exists(data_path), (
        "slugify_data.json must exist alongside implementation.py "
        "for slugify to function correctly."
    )
    yield


# ---------------------------------------------------------------------------
# Basic happy path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        # Arrange
        input_str = "Hello, World!"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "hello-world"

    def test_apostrophe_removal_with_empty_separator(self):
        # Arrange
        input_str = "Madam, I'm Adam"

        # Act
        result = slugify(input_str, separator="")

        # Assert
        assert result == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        # Arrange
        input_str = "StUdLy CaPs"

        # Act
        result = slugify(input_str, lowercase=False)

        # Assert
        assert result == "StUdLy-CaPs"

    def test_truncate_option(self):
        # Arrange
        input_str = "Call me maybe"

        # Act
        result = slugify(input_str, truncate=10)

        # Assert
        assert result == "call-me"

    def test_mixed_language_with_ignore(self):
        # Arrange
        input_str = "你好，世界"

        # Act
        result = slugify(input_str, ignore=["你", "好"])

        # Assert
        assert result == "你好-shi-jie"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        # Arrange
        input_str = "  foo   bar  "

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        # Arrange
        input_str = "foo    bar    baz"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "foo-bar-baz"

    def test_tabs_and_newlines_are_not_treated_as_spaces_by_default(self):
        # NOTE: Depending on implementation, tab/newline characters may not
        # be categorized as Unicode "Zs" (space separator), so this test
        # verifies the actual behavior: they are dropped (since they belong
        # to control categories not handled), and words are still detected.
        # Arrange
        input_str = "foo\tbar\nbaz"

        # Act
        result = slugify(input_str)

        # Assert
        # Since \t and \n are control characters (category 'Cc'), they are
        # dropped entirely, causing words to merge without a space.
        assert result == "foobarbaz"

    def test_only_whitespace_input_returns_none(self):
        # Arrange
        input_str = "     "

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None


# ---------------------------------------------------------------------------
# Empty / invalid input handling
# ---------------------------------------------------------------------------

class TestSlugifyEmptyAndInvalidInput:
    def test_empty_string_returns_none(self):
        # Arrange
        input_str = ""

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None

    def test_punctuation_only_returns_none(self):
        # Arrange
        input_str = "!!!???..."

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None

    def test_none_like_input_is_handled_gracefully(self):
        # According to spec, input must be a valid string; but let's ensure
        # falsy input triggers None return without raising an exception.
        # Arrange
        input_str = ""

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, separator="_")

        # Assert
        assert result == "hello_world"

    def test_custom_separator_multi_character(self):
        # Arrange
        input_str = "Hello World Again"

        # Act
        result = slugify(input_str, separator="--")

        # Assert
        assert result == "hello--world--again"

    def test_empty_separator_concatenates_words(self):
        # Arrange
        input_str = "one two three"

        # Act
        result = slugify(input_str, separator="")

        # Assert
        assert result == "onetwothree"


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestSlugifyLowercase:
    def test_lowercase_default_true(self):
        # Arrange
        input_str = "MIXED Case Input"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "mixed-case-input"

    def test_lowercase_explicit_false_preserves_case(self):
        # Arrange
        input_str = "MIXED Case Input"

        # Act
        result = slugify(input_str, lowercase=False)

        # Assert
        assert result == "MIXED-Case-Input"


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_exact_word_boundary(self):
        # Arrange
        input_str = "Call me maybe"

        # Act
        result = slugify(input_str, truncate=10)

        # Assert
        assert result == "call-me"

    def test_truncate_very_small_value_returns_none(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, truncate=1)

        # Assert
        # No word fits within a truncate limit of 1 character.
        assert result is None

    def test_truncate_value_of_two_returns_none_for_longer_words(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, truncate=2)

        # Assert
        assert result is None

    def test_truncate_allows_first_short_word(self):
        # Arrange
        input_str = "Hi there friend"

        # Act
        result = slugify(input_str, truncate=2)

        # Assert
        assert result == "hi"

    def test_truncate_none_means_no_truncation(self):
        # Arrange
        input_str = "This is a longer sentence for testing"

        # Act
        result = slugify(input_str, truncate=None)

        # Assert
        assert result == "this-is-a-longer-sentence-for-testing"

    def test_truncate_zero_is_treated_as_no_truncation(self):
        # Per implementation, truncate > 0 check means truncate=0 is ignored.
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, truncate=0)

        # Assert
        assert result == "hello-world"

    def test_truncate_negative_is_treated_as_no_truncation(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, truncate=-5)

        # Assert
        assert result == "hello-world"

    def test_truncate_exact_length_match(self):
        # Arrange
        input_str = "abcde fghij"

        # Act
        result = slugify(input_str, truncate=5)

        # Assert
        assert result == "abcde"

    def test_truncate_with_separator_length_considered(self):
        # Arrange
        input_str = "ab cd ef"

        # Act
        # "ab" (2) + "-" (1) + "cd" (2) = 5, "ef" would exceed limit of 5
        result = slugify(input_str, truncate=5)

        # Assert
        assert result == "ab-cd"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnore:
    def test_ignore_single_character_as_string(self):
        # Arrange
        input_str = "100% pure"

        # Act
        result = slugify(input_str, ignore="%")

        # Assert
        assert result == "100%-pure"

    def test_ignore_list_of_characters(self):
        # Arrange
        input_str = "你好，世界"

        # Act
        result = slugify(input_str, ignore=["你", "好"])

        # Assert
        assert result == "你好-shi-jie"

    def test_ignore_none_default_behavior(self):
        # Arrange
        input_str = "100% pure"

        # Act
        result = slugify(input_str, ignore=None)

        # Assert
        assert result == "100-pure"

    def test_ignore_characters_not_present_in_input(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str, ignore=["@", "#"])

        # Assert
        assert result == "hello-world"

    def test_ignore_preserves_punctuation_character(self):
        # Arrange
        input_str = "Hello! World!"

        # Act
        result = slugify(input_str, ignore=["!"])

        # Assert
        assert result == "hello!-world!"


# ---------------------------------------------------------------------------
# Unicode / transliteration tests
# ---------------------------------------------------------------------------

class TestSlugifyUnicodeTransliteration:
    def test_accented_character_transliteration(self):
        # Arrange
        input_str = "café"

        # Act
        result = slugify(input_str)

        # Assert
        # 'é' (codepoint 233) should transliterate to 'e' per slugify_data.json
        assert result == "cafe"

    def test_chinese_characters_transliteration(self):
        # Arrange
        input_str = "你好"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "ni-hao"

    def test_chinese_characters_with_punctuation(self):
        # Arrange
        input_str = "你好，世界"

        # Act
        result = slugify(input_str)

        # Assert
        # Without ignore, both characters get transliterated (你好 -> ni hao,
        # 世界 -> shi jie assuming lookup data provides these mappings)
        assert result == "ni-hao-shi-jie"

    def test_mixed_unicode_and_ascii(self):
        # Arrange
        input_str = "café your day"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "cafe-your-day"


# ---------------------------------------------------------------------------
# Combined option tests
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_combined_separator_and_lowercase_false(self):
        # Arrange
        input_str = "Hello World Example"

        # Act
        result = slugify(input_str, separator="_", lowercase=False)

        # Assert
        assert result == "Hello_World_Example"

    def test_combined_truncate_and_custom_separator(self):
        # Arrange
        input_str = "one two three four"

        # Act
        result = slugify(input_str, separator="_", truncate=7)

        # Assert
        # "one" (3) + "_" (1) + "two" (3) = 7 fits exactly
        assert result == "one_two"

    def test_combined_ignore_and_lowercase_false(self):
        # Arrange
        input_str = "100% Pure JUICE"

        # Act
        result = slugify(input_str, ignore=["%"], lowercase=False)

        # Assert
        assert result == "100%-Pure-JUICE"

    def test_combined_all_options(self):
        # Arrange
        input_str = "Café LOUD! Noise"

        # Act
        result = slugify(
            input_str,
            separator="_",
            lowercase=True,
            truncate=20,
            ignore=["!"],
        )

        # Assert
        assert result == "cafe_loud!_noise"


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestSlugifyEdgeCases:
    def test_single_word_input(self):
        # Arrange
        input_str = "Hello"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "hello"

    def test_numbers_in_string(self):
        # Arrange
        input_str = "Room 101"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "room-101"

    def test_numbers_only_input(self):
        # Arrange
        input_str = "12345"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "12345"

    def test_special_characters_removed(self):
        # Arrange
        input_str = "Special@#$%^&*()Characters"

        # Act
        result = slugify(input_str)

        # Assert
        assert result == "specialcharacters"

    def test_string_with_only_symbols_and_spaces_returns_none(self):
        # Arrange
        input_str = "   @#$%^&*()   "

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None

    def test_repeated_separators_do_not_appear(self):
        # Arrange
        input_str = "foo -- bar"

        # Act
        result = slugify(input_str)

        # Assert
        # dashes are punctuation and dropped; words "foo" and "bar" joined normally
        assert result == "foo-bar"

    def test_long_input_without_truncate(self):
        # Arrange
        input_str = "word " * 50
        expected_words = ["word"] * 50
        expected = "-".join(expected_words)

        # Act
        result = slugify(input_str)

        # Assert
        assert result == expected

    def test_unicode_normalization_equivalence(self):
        # Arrange: Using precomposed vs decomposed form of 'é'
        precomposed = "cafe\u0301"  # e + combining acute accent
        # Act
        result = slugify(precomposed)

        # Assert
        assert result == "cafe"

    def test_string_with_only_newline_characters_returns_none(self):
        # Arrange
        input_str = "\n\n\n"

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None

    def test_case_with_digits_and_ignore(self):
        # Arrange
        input_str = "Price: $100.00!"

        # Act
        result = slugify(input_str, ignore=["$", "."])

        # Assert
        assert result == "price-$100.00"


# ---------------------------------------------------------------------------
# Return type validation
# ---------------------------------------------------------------------------

class TestSlugifyReturnTypes:
    def test_return_type_is_str_on_success(self):
        # Arrange
        input_str = "Hello World"

        # Act
        result = slugify(input_str)

        # Assert
        assert isinstance(result, str)

    def test_return_type_is_none_on_failure(self):
        # Arrange
        input_str = "!!!"

        # Act
        result = slugify(input_str)

        # Assert
        assert result is None