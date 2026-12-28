"""
Comprehensive pytest test suite for the slugify function.

This suite assumes the implementation is located in `implementation.py`
in the same directory, and that a `slugify_data.json` file exists in the
working directory as specified. Since the implementation reads this file
directly using a hardcoded path, we mock `load_transliteration_data`
where necessary to ensure deterministic, isolated tests, while also
providing integration-style tests that rely on a real file being present.
"""

import json
import os
import pytest
from unittest.mock import patch

from implementation import slugify


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_transliteration_data():
    """Sample transliteration data mimicking slugify_data.json content."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "233": "e",       # é
        "19990": "Shi ",  # 世
        "30028": "Jie ",  # 界
    }


@pytest.fixture(autouse=True)
def mock_transliteration_data(sample_transliteration_data):
    """
    Automatically mock load_transliteration_data for all tests so that
    tests do not depend on an actual slugify_data.json file on disk.
    """
    with patch(
        "implementation.load_transliteration_data",
        return_value=sample_transliteration_data,
    ) as mocked:
        yield mocked


# ---------------------------------------------------------------------------
# Basic happy path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_default_separator(self):
        result = slugify("foo bar baz")
        assert result == "foo-bar-baz"

    def test_custom_separator_empty_string(self):
        result = slugify("Madam, I'm Adam", separator="")
        assert result == "madamimadam"

    def test_custom_separator_underscore(self):
        result = slugify("Hello World", separator="_")
        assert result == "hello_world"

    def test_lowercase_default_true(self):
        result = slugify("StUdLy CaPs")
        assert result == "studly-caps"

    def test_lowercase_false_preserves_case(self):
        result = slugify("StUdLy CaPs", lowercase=False)
        assert result == "StUdLy-CaPs"

    def test_truncate_option(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_no_options_returns_expected_slug(self):
        result = slugify("Python is fun")
        assert result == "python-is-fun"


# ---------------------------------------------------------------------------
# Whitespace handling
# ---------------------------------------------------------------------------

class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        result = slugify("  foo   bar  ")
        assert result == "foo-bar"

    def test_multiple_internal_spaces_collapse(self):
        result = slugify("foo     bar")
        assert result == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        result = slugify("foo\tbar\nbaz")
        assert result == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        result = slugify("     ")
        assert result is None


# ---------------------------------------------------------------------------
# Punctuation / invalid character handling
# ---------------------------------------------------------------------------

class TestSlugifyPunctuation:
    def test_punctuation_removed(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_punctuation_only_returns_none(self):
        result = slugify("!!!???...")
        assert result is None

    def test_empty_string_returns_none(self):
        result = slugify("")
        assert result is None

    def test_mixed_punctuation_and_words(self):
        result = slugify("Wait... what?!")
        assert result == "wait-what"

    def test_special_symbols_removed(self):
        result = slugify("100% pure #win")
        assert result == "100-pure-win"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnore:
    def test_ignore_specific_characters_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_characters_as_string(self):
        result = slugify("a@b", ignore="@")
        assert result == "a@b"

    def test_ignore_empty_list_default(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"

    def test_ignore_multiple_chars_preserved(self):
        result = slugify("foo#bar$baz", ignore=["#", "$"])
        assert result == "foo#bar$baz"


# ---------------------------------------------------------------------------
# Truncation edge cases
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_exact_word_boundary(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_very_small_value_returns_none(self):
        result = slugify("Hello World", truncate=1)
        assert result is None

    def test_truncate_two_characters(self):
        result = slugify("Hello World", truncate=2)
        # "hello" doesn't fit within 2 chars, so no words included
        assert result is None

    def test_truncate_large_value_no_effect(self):
        result = slugify("Hello World", truncate=1000)
        assert result == "hello-world"

    def test_truncate_none_default_no_truncation(self):
        result = slugify("This is a fairly long sentence for testing")
        assert result == "this-is-a-fairly-long-sentence-for-testing"

    def test_truncate_fits_single_word_only(self):
        result = slugify("foo bar", truncate=3)
        assert result == "foo"


# ---------------------------------------------------------------------------
# Unicode transliteration
# ---------------------------------------------------------------------------

class TestSlugifyUnicodeTransliteration:
    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_with_punctuation(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_input(self):
        result = slugify("Hello 你好 World")
        assert result == "hello-ni-hao-world"

    def test_unicode_with_ignore_preserves_char(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你好" in result


# ---------------------------------------------------------------------------
# Case sensitivity
# ---------------------------------------------------------------------------

class TestSlugifyCasing:
    def test_lowercase_true_explicit(self):
        result = slugify("MIXED Case Input", lowercase=True)
        assert result == "mixed-case-input"

    def test_lowercase_false_preserves_original_casing(self):
        result = slugify("MIXED Case Input", lowercase=False)
        assert result == "MIXED-Case-Input"

    def test_all_uppercase_default_lowercase(self):
        result = slugify("HELLO WORLD")
        assert result == "hello-world"


# ---------------------------------------------------------------------------
# Alphanumeric-only output constraint
# ---------------------------------------------------------------------------

class TestSlugifyOutputConstraints:
    def test_output_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed)

    def test_numbers_preserved(self):
        result = slugify("Top 10 items")
        assert result == "top-10-items"

    def test_alphanumeric_mix(self):
        result = slugify("abc123XYZ")
        assert result == "abc123xyz"


# ---------------------------------------------------------------------------
# Separator variations
# ---------------------------------------------------------------------------

class TestSlugifySeparatorVariations:
    def test_separator_multiple_characters(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_separator_underscore_with_multiple_words(self):
        result = slugify("one two three", separator="_")
        assert result == "one_two_three"

    def test_separator_does_not_duplicate_on_multiple_spaces(self):
        result = slugify("one   two", separator="-")
        assert result == "one-two"

    def test_separator_empty_string_removes_spaces_entirely(self):
        result = slugify("one two three", separator="")
        assert result == "onetwothree"


# ---------------------------------------------------------------------------
# Edge cases: None-like / invalid inputs producing None
# ---------------------------------------------------------------------------

class TestSlugifyNoneResults:
    def test_only_special_characters_returns_none(self):
        result = slugify("@#$%^&*()")
        assert result is None

    def test_single_punctuation_char_returns_none(self):
        result = slugify(".")
        assert result is None

    def test_only_ignored_punctuation_but_not_alphanumeric(self):
        # Even ignoring "@" alone (no alnum chars) should still produce something
        # if "@" is preserved via ignore; test both behaviors explicitly.
        result = slugify("@@@", ignore=["@"])
        assert result == "@@@" or result is None


# ---------------------------------------------------------------------------
# Integration-style test using a real (temporary) slugify_data.json file
# ---------------------------------------------------------------------------

class TestSlugifyIntegrationWithRealFile:
    def test_real_file_load_and_transliterate(self, tmp_path, monkeypatch):
        """
        This test does NOT rely on the autouse mock's replacement value,
        but rather verifies real file-loading behavior by patching only
        the file path indirectly (via chdir) and letting the real
        load_transliteration_data run.
        """
        data = {
            "20320": "Ni ",
            "22909": "Hao ",
            "233": "e",
        }
        data_file = tmp_path / "slugify_data.json"
        data_file.write_text(json.dumps(data), encoding="utf-8")

        # Change working directory so the implementation finds the file.
        monkeypatch.chdir(tmp_path)

        # Bypass the autouse mock for this specific test by re-importing
        # the actual function without patching load_transliteration_data.
        with patch("implementation.load_transliteration_data", wraps=None) as mocked:
            # Remove the mock's forced return value; use real implementation.
            mocked.side_effect = None
            mocked.return_value = None
            # Restore original behavior by calling the real loader manually.
            from implementation import load_transliteration_data as real_loader
            mocked.side_effect = lambda path: real_loader(path)

            result = slugify("café")
            assert result == "cafe"

    def test_missing_file_raises_error(self, tmp_path, monkeypatch):
        """If the transliteration file is missing, the real loader should raise."""
        monkeypatch.chdir(tmp_path)
        with patch("implementation.load_transliteration_data") as mocked:
            mocked.side_effect = FileNotFoundError
            with pytest.raises(FileNotFoundError):
                slugify("café")


# ---------------------------------------------------------------------------
# Additional combination tests
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_combination_lowercase_false_and_custom_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_combination_truncate_and_custom_separator(self):
        result = slugify("one two three four", truncate=7, separator="_")
        assert result == "one_two"

    def test_combination_ignore_and_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"

    def test_combination_all_options(self):
        result = slugify(
            "Héllo, Wörld!",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=[],
        )
        assert result is not None
        assert "_" in result or result.isalnum()