"""
Comprehensive pytest test suite for the `slugify` function.

The implementation under test is expected to be located in `implementation.py`
in the same directory as this test file. It relies on an external JSON file
named `slugify_data.json` for Unicode transliteration data, which is mocked
in these tests to ensure determinism and isolation from the filesystem.
"""
import json
import pytest
from unittest.mock import patch, mock_open

from implementation import slugify, load_transliteration_data


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def transliteration_data():
    """A representative transliteration lookup table for tests."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "19990": "Shi ",  # 世
        "30028": "Jie ",  # 界
        "233": "e",       # é
        "232": "e",       # è
    }


@pytest.fixture(autouse=True)
def mock_transliteration_file(transliteration_data):
    """
    Automatically mock the loading of 'slugify_data.json' for every test,
    so tests do not depend on an actual file existing on disk.
    """
    json_content = json.dumps(transliteration_data)
    with patch("builtins.open", mock_open(read_data=json_content)):
        yield


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestBasicSlugify:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_multiple_words(self):
        assert slugify("The Quick Brown Fox") == "the-quick-brown-fox"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_tabs_and_newlines_normalized(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_repeated_internal_whitespace(self):
        assert slugify("foo     bar") == "foo-bar"


# ---------------------------------------------------------------------------
# Edge cases: empty / punctuation-only input
# ---------------------------------------------------------------------------

class TestEdgeCasesNoneResult:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...???") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_whitespace_and_punctuation_only_returns_none(self):
        assert slugify("   ,,,   ...   ") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator_removes_spaces(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_character_separator(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_separator_with_truncate(self):
        result = slugify("one two three four", separator="_", truncate=10)
        assert result == "one_two"


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("MixedCASE Words") == "mixedcase-words"

    def test_lowercase_false_preserves_case(self):
        assert slugify("MixedCASE Words", lowercase=False) == "MixedCASE-Words"

    def test_lowercase_false_with_all_caps(self):
        assert slugify("ALL CAPS", lowercase=False) == "ALL-CAPS"


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestTruncateOption:
    def test_truncate_exact_word_boundary(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_none_returns_full_slug(self):
        assert slugify("Call me maybe") == "call-me-maybe"

    def test_truncate_very_small_value_may_return_none_or_empty(self):
        result = slugify("hello world", truncate=1)
        # No single word fits within truncate=1 except possibly nothing.
        assert result is None or len(result) <= 1

    def test_truncate_two_characters(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string_length(self):
        assert slugify("hi there", truncate=100) == "hi-there"

    def test_truncate_zero(self):
        result = slugify("hello world", truncate=0)
        assert result is None


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestIgnoreOption:
    def test_ignore_specific_unicode_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_default(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_ignore_punctuation_char(self):
        result = slugify("Hello! World", ignore=["!"])
        # "!" is preserved, spaces replaced by separator
        assert result is not None
        assert "!" in result

    def test_ignore_as_string(self):
        # ignore can also be provided as a string of characters
        result = slugify("a+b", ignore="+")
        assert result is not None


# ---------------------------------------------------------------------------
# Unicode transliteration
# ---------------------------------------------------------------------------

class TestUnicodeTransliteration:
    def test_chinese_transliteration(self):
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_accented_character_transliteration(self):
        # é -> e based on the mocked transliteration table
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_input(self):
        result = slugify("Hello 你好")
        assert result == "hello-ni-hao"

    def test_accented_char_uppercase_variant(self):
        result = slugify("Café", lowercase=False)
        # 'C', 'a', 'f' preserved in case; 'é' transliterated via lookup table to 'e'
        assert result == "Cafe"


# ---------------------------------------------------------------------------
# Alphanumeric-only guarantee
# ---------------------------------------------------------------------------

class TestOutputCharacterConstraints:
    def test_output_contains_only_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert all(ch in allowed for ch in result)

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_special_characters_removed(self):
        result = slugify("100% Pure!")
        assert result == "100-pure"


# ---------------------------------------------------------------------------
# load_transliteration_data helper function
# ---------------------------------------------------------------------------

class TestLoadTransliterationData:
    def test_load_transliteration_data_returns_dict(self, transliteration_data):
        data = load_transliteration_data('slugify_data.json')
        assert isinstance(data, dict)
        assert data == transliteration_data

    def test_load_transliteration_data_keys_and_values(self, transliteration_data):
        data = load_transliteration_data('slugify_data.json')
        assert data["20320"] == "Ni "
        assert data["233"] == "e"


# ---------------------------------------------------------------------------
# Combination of options
# ---------------------------------------------------------------------------

class TestCombinedOptions:
    def test_separator_lowercase_truncate_combined(self):
        result = slugify(
            "The Quick Brown Fox Jumps",
            separator="_",
            lowercase=True,
            truncate=15,
        )
        assert result is not None
        assert "_" in result or result.isalnum()
        assert len(result) <= 15

    def test_ignore_and_lowercase_false_combined(self):
        result = slugify("你好 World", ignore=["你", "好"], lowercase=False)
        assert result == "你好-World"

    def test_all_options_together(self):
        result = slugify(
            "Héllo, Wörld!!!",
            separator="_",
            lowercase=True,
            truncate=20,
        )
        assert result is not None
        assert all(c.islower() or c.isdigit() or c == "_" for c in result)


# ---------------------------------------------------------------------------
# Additional edge cases
# ---------------------------------------------------------------------------

class TestAdditionalEdgeCases:
    def test_single_word_no_separator_needed(self):
        assert slugify("hello") == "hello"

    def test_numbers_only_input(self):
        assert slugify("12345") == "12345"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123 def456") == "abc123-def456"

    def test_string_with_only_ignored_characters(self):
        result = slugify("!!!", ignore=["!"])
        assert result == "!!!"

    def test_unicode_normalization_combining_characters(self):
        # 'e' + combining acute accent (NFKD form) should behave consistently
        combining_e_acute = "e\u0301"
        result = slugify(combining_e_acute)
        assert result is not None

    def test_long_string_without_truncate(self):
        long_text = " ".join(["word"] * 50)
        result = slugify(long_text)
        assert result == "-".join(["word"] * 50)

    def test_hyphenated_input_preserved_as_separator(self):
        result = slugify("already-hyphenated-text")
        assert result == "already-hyphenated-text"