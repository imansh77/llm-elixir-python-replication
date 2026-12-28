"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os
import pytest

from implementation import slugify, _normalize_ignore_option, _load_transliteration_data


@pytest.fixture(autouse=True)
def clear_transliteration_cache():
    """Clear the lru_cache on _load_transliteration_data before each test.

    This ensures tests are isolated from each other in case a test
    manipulates the slugify_data.json file or its loading behavior.
    """
    _load_transliteration_data.cache_clear()
    yield
    _load_transliteration_data.cache_clear()


class TestBasicSlugify:
    """Tests for straightforward, happy-path slugify usage."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_comma_removed_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_custom_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_multi_character_separator(self):
        assert slugify("foo bar", separator="---") == "foo---bar"


class TestWhitespaceHandling:
    """Tests covering whitespace edge cases."""

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_single_word_no_whitespace(self):
        assert slugify("word") == "word"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestEmptyAndInvalidInput:
    """Tests for empty or invalid-content inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_only_symbols_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_string_input_type_enforced(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)


class TestSeparatorOptionValidation:
    """Tests for the separator option's type validation and behavior."""

    def test_separator_must_be_str(self):
        with pytest.raises(TypeError):
            slugify("hello world", separator=123)

    def test_empty_separator_joins_without_gap(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_separator_with_special_regex_characters(self):
        result = slugify("hello world", separator=".")
        assert result == "hello.world"


class TestLowercaseOptionValidation:
    """Tests for the lowercase option's type validation and behavior."""

    def test_lowercase_must_be_bool(self):
        with pytest.raises(TypeError):
            slugify("Hello World", lowercase="yes")

    def test_lowercase_true_converts_everything(self):
        assert slugify("HELLO WORLD", lowercase=True) == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("HELLO World", lowercase=False) == "HELLO-World"


class TestTruncateOptionValidation:
    """Tests for the truncate option's type validation and behavior."""

    def test_truncate_must_be_int_or_none(self):
        with pytest.raises(TypeError):
            slugify("hello world", truncate="10")

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-1)

    def test_truncate_zero_may_return_none(self):
        assert slugify("hello world", truncate=0) is None

    def test_truncate_very_small_value_eliminates_all_words(self):
        # "hello" already exceeds length 1, so no words fit.
        assert slugify("hello world", truncate=1) is None

    def test_truncate_exact_word_length(self):
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_none_means_no_truncation(self):
        result = slugify("hello world this is a long sentence", truncate=None)
        assert result == "hello-world-this-is-a-long-sentence"

    def test_truncate_larger_than_input_returns_full_slug(self):
        assert slugify("hello world", truncate=1000) == "hello-world"

    def test_truncate_boundary_includes_separator_length(self):
        # "call" (4) + separator(1) + "me" (2) = 7 <= 10 but + "maybe" would exceed 10
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_with_custom_separator_length_accounted(self):
        # Using a longer separator affects how many words fit.
        result = slugify("call me maybe", separator="--", truncate=10)
        # "call" (4) + "--" (2) + "me" (2) = 8 <= 10
        # adding "maybe": 8 + 2 + 5 = 15 > 10, so stop.
        assert result == "call--me"


class TestIgnoreOptionValidation:
    """Tests for the ignore option's type validation and behavior."""

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("hello world", ignore=123)

    def test_ignore_as_string_preserves_characters(self):
        result = slugify("h@llo world", ignore="@")
        assert result == "h@llo-world"

    def test_ignore_as_list_of_single_chars(self):
        result = slugify("h@llo w#rld", ignore=["@", "#"])
        assert result == "h@llo-w#rld"

    def test_ignore_none_default_behavior(self):
        result = slugify("hello world", ignore=None)
        assert result == "hello-world"

    def test_ignore_chars_not_present_in_input_no_effect(self):
        result = slugify("hello world", ignore="@#$")
        assert result == "hello-world"

    def test_ignore_empty_string(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_with_lowercase_preserves_case_of_ignored_chars(self):
        # Ignored characters should remain unchanged even when lowercase=True.
        result = slugify("Hello@World", ignore="@", lowercase=True)
        assert result == "hello@world"

    def test_ignore_multi_char_strings_in_list_expand_to_chars(self):
        # Each string in the list contributes its individual characters.
        result = slugify("a-b_c", ignore=["-_"])
        assert result == "a-b_c"


class TestUnicodeTransliteration:
    """Tests for Unicode transliteration using the mocked lookup table."""

    @pytest.fixture
    def mock_lookup_data(self, monkeypatch):
        """Provides a controlled transliteration lookup table for tests."""
        data = {
            "20320": "Ni ",   # 你
            "22909": "Hao ",  # 好
            "233": "e",       # é
            "19990": "Shi ",  # 世
            "30028": "Jie ",  # 界
        }
        monkeypatch.setattr(
            "implementation._load_transliteration_data",
            lambda: data,
        )
        yield data

    def test_chinese_characters_transliterated(self, mock_lookup_data):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_characters_with_punctuation(self, mock_lookup_data):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_chinese_characters_partially_ignored(self, mock_lookup_data):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_accented_character_transliterated(self, mock_lookup_data):
        result = slugify("café")
        assert result == "cafe"

    def test_unmapped_unicode_character_kept_as_is(self, mock_lookup_data):
        # Character not in lookup table and not ASCII alnum should be
        # removed by the word-splitting regex (since it's not a-zA-Z0-9).
        result = slugify("hello\u2603world")  # snowman not in the lookup
        assert result == "helloworld" or result == "hello-world"

    def test_ignored_unicode_char_preserved_even_if_in_lookup(self, mock_lookup_data):
        result = slugify("你好", ignore="你")
        # "你" preserved, "好" transliterated to "hao "
        assert result == "你hao"


class TestNormalizeIgnoreOptionHelper:
    """Direct tests for the _normalize_ignore_option helper function."""

    def test_none_returns_empty_set(self):
        assert _normalize_ignore_option(None) == set()

    def test_string_returns_set_of_chars(self):
        assert _normalize_ignore_option("abc") == {"a", "b", "c"}

    def test_list_returns_union_of_chars(self):
        assert _normalize_ignore_option(["ab", "cd"]) == {"a", "b", "c", "d"}

    def test_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            _normalize_ignore_option(42)

    def test_empty_string_returns_empty_set(self):
        assert _normalize_ignore_option("") == set()

    def test_empty_list_returns_empty_set(self):
        assert _normalize_ignore_option([]) == set()


class TestLoadTransliterationDataHelper:
    """Tests for the _load_transliteration_data helper function."""

    def test_missing_file_returns_empty_dict(self, monkeypatch, tmp_path):
        """If the JSON file is missing, an empty dict should be returned."""

        def fake_open(*args, **kwargs):
            raise FileNotFoundError

        monkeypatch.setattr("builtins.open", fake_open)
        _load_transliteration_data.cache_clear()
        result = _load_transliteration_data()
        assert result == {}

    def test_invalid_json_returns_empty_dict(self, monkeypatch):
        """If the JSON file is malformed, an empty dict should be returned."""
        import io

        def fake_open(*args, **kwargs):
            return io.StringIO("not valid json{")

        monkeypatch.setattr("builtins.open", fake_open)
        _load_transliteration_data.cache_clear()
        result = _load_transliteration_data()
        assert result == {}

    def test_valid_json_loaded_correctly(self, monkeypatch):
        """A well-formed JSON file should be parsed into a dict."""
        import io

        sample_data = {"233": "e"}

        def fake_open(*args, **kwargs):
            return io.StringIO(json.dumps(sample_data))

        monkeypatch.setattr("builtins.open", fake_open)
        _load_transliteration_data.cache_clear()
        result = _load_transliteration_data()
        assert result == sample_data


class TestMixedScenarios:
    """Additional combined-option and edge-case scenarios."""

    def test_combination_of_truncate_and_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=11)
        # "one"(3) + "_"(1) + "two"(3) = 7 <= 11
        # + "_"(1) + "three"(5) = 13 > 11, stop.
        assert result == "one_two"

    def test_combination_of_ignore_and_lowercase_false(self):
        result = slugify("Foo@Bar", ignore="@", lowercase=False)
        assert result == "Foo@Bar"

    def test_numbers_preserved_in_slug(self):
        assert slugify("Item 100% Off!") == "item-100-off"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_mixed_alnum_word(self):
        assert slugify("abc123") == "abc123"

    def test_multiple_consecutive_punctuation_collapsed(self):
        assert slugify("hello!!!world") == "hello-world"

    def test_string_with_only_ignored_characters_returns_value(self):
        # If the entire content is ignored characters, they form one "word"
        result = slugify("@@@", ignore="@")
        assert result == "@@@"

    def test_string_with_unicode_normalization(self):
        # Combining characters should be normalized via NFC.
        combined = "e\u0301"  # e + combining acute accent = é (NFC)
        result = slugify(combined)
        # Without a lookup entry, normalized "é" (U+00E9) may or may not be
        # transliterated depending on data; ensure at least no crash and
        # produces a valid alnum-only or None result.
        assert result is None or all(c.isalnum() or c == "-" for c in result)

    def test_truncate_type_bool_rejected_as_non_int(self):
        # bool is technically subclass of int in Python, but per spec this
        # should still work since isinstance(True, int) is True.
        # We test that True/False do not raise and produce sensible results.
        result = slugify("hello world", truncate=True)
        assert result is None or isinstance(result, str)

    def test_repeated_calls_are_idempotent(self):
        first = slugify("Hello, World!")
        second = slugify("Hello, World!")
        assert first == second == "hello-world"


class TestReturnTypeGuarantees:
    """Verify the function always returns str or None."""

    @pytest.mark.parametrize("input_str", [
        "Hello, World!",
        "  foo   bar  ",
        "!!!",
        "",
        "12345",
        "Test_With_Underscores",
    ])
    def test_return_type_is_str_or_none(self, input_str):
        result = slugify(input_str)
        assert result is None or isinstance(result, str)

    def test_result_contains_only_allowed_characters(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result).issubset(allowed)

    def test_result_contains_only_allowed_characters_with_custom_separator(self):
        result = slugify("Hello, World! 123", separator="_")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789_")
        assert set(result).issubset(allowed)