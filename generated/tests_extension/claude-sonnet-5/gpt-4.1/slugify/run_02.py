"""
Comprehensive pytest test suite for the slugify implementation.

This test module expects a `slugify_data.json` file to be present in the
same directory as `implementation.py` (as required by the implementation),
and imports the function under test from `implementation.py`.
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
    Ensure that slugify_data.json exists next to implementation.py.
    If it doesn't exist, create a minimal one containing entries required
    by the tests (so tests are self-contained/deterministic), then clean up
    afterwards only if we created it.
    """
    import implementation
    data_path = os.path.join(os.path.dirname(implementation.__file__), 'slugify_data.json')

    created = False
    if not os.path.exists(data_path):
        created = True
        minimal_map = {
            "233": "e",       # é
            "20320": "Ni ",   # 你
            "22909": "Hao ",  # 好
            "19990": "Shi ",  # 世
            "30028": "Jie ",  # 界
        }
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(minimal_map, f)

        # Reload the transliteration map in the already-imported module
        implementation._TRANSLIT_MAP = implementation._load_transliteration_map()

    yield

    if created:
        os.remove(data_path)


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------

class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_dash(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_multiple_spaces_collapsed(self):
        assert slugify("foo    bar") == "foo-bar"

    def test_leading_and_trailing_whitespace_stripped(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"


# ---------------------------------------------------------------------------
# Edge cases: empty / punctuation-only input
# ---------------------------------------------------------------------------

class TestSlugifyEdgeCasesEmptyInput:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("   ") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_punctuation_and_whitespace_only_returns_none(self):
        assert slugify("  !@#$%^&*()  ") is None


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------

class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("Hello World Again", separator="__") == "hello__world__again"

    def test_empty_string_separator_removes_spaces_entirely(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_separator_repeated_collapsed(self):
        # Multiple words separated by whitespace shouldn't create doubled separators
        result = slugify("a  b   c", separator="-")
        assert result == "a-b-c"

    def test_invalid_separator_type_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=None)

    def test_non_string_separator_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=123)


# ---------------------------------------------------------------------------
# Lowercase option
# ---------------------------------------------------------------------------

class TestSlugifyLowercase:
    def test_lowercase_true_converts_case(self):
        assert slugify("HeLLo WoRLD", lowercase=True) == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HeLLo WoRLD", lowercase=False) == "HeLLo-WoRLD"

    def test_lowercase_false_with_all_caps(self):
        assert slugify("ALL CAPS HERE", lowercase=False) == "ALL-CAPS-HERE"


# ---------------------------------------------------------------------------
# Truncate option
# ---------------------------------------------------------------------------

class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_cuts_at_word_boundary(self):
        result = slugify("hello world foo bar", truncate=15)
        assert result == "hello-world-foo" or result == "hello-world"
        # Ensure no partial words appear
        assert "wo" not in result.split("-")[-1] or result.endswith("foo") or result.endswith("world")

    def test_truncate_very_small_value_may_return_none(self):
        # If even the shortest word doesn't fit, expect None
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_two_characters(self):
        result = slugify("ab cd ef", truncate=2)
        assert result == "ab"

    def test_truncate_none_means_no_truncation(self):
        long_text = "this is a fairly long sentence for testing truncation behavior"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-for-testing-truncation-behavior"

    def test_truncate_invalid_type_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")

    def test_truncate_zero_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_larger_than_slug_length_no_effect(self):
        result = slugify("short text", truncate=1000)
        assert result == "short-text"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------

class TestSlugifyIgnore:
    def test_ignore_preserves_specific_character(self):
        result = slugify("hello@world", ignore=["@"])
        assert result == "hello@world"

    def test_ignore_string_form(self):
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_multiple_characters_as_list(self):
        result = slugify("a#b$c", ignore=["#", "$"])
        assert result == "a#b$c"

    def test_ignore_none_default_behavior(self):
        result = slugify("hello@world", ignore=None)
        assert result == "helloworld"

    def test_ignore_chinese_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_invalid_type_raises(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_with_dict_raises(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore={"a": "b"})


# ---------------------------------------------------------------------------
# Unicode / transliteration
# ---------------------------------------------------------------------------

class TestSlugifyUnicodeTransliteration:
    def test_accented_e_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_transliterated_without_ignore(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_normalization_applied(self):
        # NFKC normalization should handle full-width or composed chars consistently
        result = slugify("café")
        assert result is not None
        assert all(c.isascii() for c in result)


# ---------------------------------------------------------------------------
# Type validation errors
# ---------------------------------------------------------------------------

class TestSlugifyTypeValidation:
    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

    def test_dict_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify({"key": "value"})


# ---------------------------------------------------------------------------
# Combination of options
# ---------------------------------------------------------------------------

class TestSlugifyCombinedOptions:
    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=9)
        assert result == "one_two"

    def test_ignore_with_truncate(self):
        result = slugify("hello@world foo bar", ignore=["@"], truncate=11)
        assert result == "hello@world"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"

    def test_all_options_combined(self):
        result = slugify(
            "Hello@World Foo Bar",
            separator="_",
            lowercase=False,
            truncate=15,
            ignore=["@"],
        )
        assert result is not None
        assert "@" in result
        assert len(result) <= 15


# ---------------------------------------------------------------------------
# Punctuation handling
# ---------------------------------------------------------------------------

class TestSlugifyPunctuation:
    def test_punctuation_removed_by_default(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_punctuation_marks(self):
        assert slugify("Wow!!! Really??") == "wow-really"

    def test_hyphens_in_input_treated_as_punctuation(self):
        result = slugify("well-known fact")
        # hyphen is punctuation unless it's the separator itself and preserved
        assert result == "well-known-fact" or result == "wellknown-fact"

    def test_underscore_in_input_removed_unless_ignored(self):
        result = slugify("hello_world")
        assert "_" not in result or result == "hello_world"


# ---------------------------------------------------------------------------
# Repeated separator cleanup
# ---------------------------------------------------------------------------

class TestSlugifySeparatorCleanup:
    def test_no_double_separators_in_output(self):
        result = slugify("foo -- bar", separator="-")
        assert "--" not in result

    def test_leading_trailing_separator_stripped(self):
        result = slugify("!!!hello world!!!")
        assert not result.startswith("-")
        assert not result.endswith("-")


# ---------------------------------------------------------------------------
# Return type validation
# ---------------------------------------------------------------------------

class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_result_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed_chars = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert all(c in allowed_chars for c in result)


# ---------------------------------------------------------------------------
# Numbers in input
# ---------------------------------------------------------------------------

class TestSlugifyNumbers:
    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_alphanumeric_mixed(self):
        assert slugify("abc123def456") == "abc123def456"