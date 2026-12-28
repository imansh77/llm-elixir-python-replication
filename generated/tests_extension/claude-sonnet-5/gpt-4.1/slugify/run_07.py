import json
import os
import pytest
from unittest.mock import patch, mock_open

import implementation
from implementation import slugify


@pytest.fixture
def sample_translit_map():
    """Sample transliteration map mimicking slugify_data.json structure."""
    return {
        "20320": "ni ",
        "22909": "hao ",
        "233": "e",
        "19990": "shi ",
        "30028": "jie ",
    }


class TestSlugifyBasic:
    """Basic happy-path tests based on specification examples."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_custom_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"

    def test_default_lowercase_is_true(self):
        assert slugify("FOO BAR") == "foo-bar"


class TestSlugifyWhitespace:
    """Tests for whitespace handling edge cases."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_space(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_single_word_no_separator_needed(self):
        assert slugify("hello") == "hello"


class TestSlugifyEmptyAndInvalid:
    """Tests for empty or invalid-only inputs."""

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


class TestSlugifySeparatorOptions:
    """Tests for custom separator behavior."""

    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="--") == "hello--world"

    def test_empty_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator="")

    def test_non_string_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", separator=123)

    def test_separator_collapses_repeats(self):
        # Multiple words separated should not produce double separators
        result = slugify("foo -- bar", separator="-")
        assert "--" not in result

    def test_separator_no_leading_trailing(self):
        result = slugify("  foo bar  ", separator="-")
        assert not result.startswith("-")
        assert not result.endswith("-")


class TestSlugifyLowercaseOptions:
    """Tests for lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_keeps_original_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_false_mixed_case(self):
        assert slugify("CamelCase Test", lowercase=False) == "CamelCase-Test"


class TestSlugifyTruncate:
    """Tests for truncate option including edge cases."""

    def test_truncate_exact_length(self):
        result = slugify("call me", truncate=7)
        assert result == "call-me"
        assert len(result) <= 7

    def test_truncate_cuts_without_breaking_words(self):
        result = slugify("call me maybe now", truncate=12)
        assert result is not None
        for word in result.split("-"):
            assert word in ["call", "me", "maybe", "now"]

    def test_truncate_very_small_value_may_return_none(self):
        # "call" has 4 chars; truncate=1 can't fit any word
        result = slugify("call me maybe", truncate=1)
        assert result is None

    def test_truncate_value_two(self):
        result = slugify("call me maybe", truncate=2)
        assert result is None

    def test_truncate_larger_than_slug_length(self):
        result = slugify("hi", truncate=100)
        assert result == "hi"

    def test_truncate_none_means_no_truncation(self):
        result = slugify("a very long sentence with many words", truncate=None)
        assert result == "a-very-long-sentence-with-many-words"

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_zero_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_non_int_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")

    def test_truncate_first_word_fits_exactly(self):
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", truncate=8, separator="_")
        assert result == "call_me"


class TestSlugifyIgnoreOption:
    """Tests for the ignore option."""

    def test_ignore_as_string(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_as_list(self):
        result = slugify("foo@bar", ignore=["@"])
        assert result == "foo@bar"

    def test_ignore_preserves_multiple_chars(self):
        result = slugify("foo@bar#baz", ignore=["@", "#"])
        assert result == "foo@bar#baz"

    def test_ignore_none_default_removes_punctuation(self):
        result = slugify("foo@bar", ignore=None)
        assert result == "foobar"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo bar", ignore=123)

    def test_ignore_with_unicode_chars(self):
        # Using mocked translit map behavior via patched module map
        with patch.object(implementation, '_TRANSLIT_MAP', {"20320": "ni ", "22909": "hao "}):
            result = slugify("你好，世界", ignore=["你", "好"])
            assert "你" in result
            assert "好" in result

    def test_ignore_empty_string(self):
        result = slugify("foo bar", ignore="")
        assert result == "foo-bar"

    def test_ignore_empty_list(self):
        result = slugify("foo bar", ignore=[])
        assert result == "foo-bar"


class TestSlugifyTransliteration:
    """Tests for Unicode transliteration using the lookup map."""

    def test_transliteration_with_mocked_map(self):
        with patch.object(implementation, '_TRANSLIT_MAP', {"233": "e"}):
            result = slugify("café")
            assert result == "cafe"

    def test_transliteration_chinese_characters(self):
        translit_map = {
            "20320": "ni ",
            "22909": "hao ",
        }
        with patch.object(implementation, '_TRANSLIT_MAP', translit_map):
            result = slugify("你好")
            assert result == "ni-hao"

    def test_transliteration_mixed_language(self):
        translit_map = {
            "19990": "shi ",
            "30028": "jie ",
        }
        with patch.object(implementation, '_TRANSLIT_MAP', translit_map):
            result = slugify("世界")
            assert result == "shi-jie"

    def test_transliteration_missing_codepoint_keeps_char(self):
        # If codepoint not in map, character is kept as-is (assuming it's alnum)
        with patch.object(implementation, '_TRANSLIT_MAP', {}):
            result = slugify("hello")
            assert result == "hello"

    def test_transliteration_example_with_ignore(self):
        translit_map = {
            "19990": "shi ",
            "30028": "jie ",
        }
        with patch.object(implementation, '_TRANSLIT_MAP', translit_map):
            result = slugify("你好，世界", ignore=["你", "好"])
            assert result == "你好-shi-jie"


class TestSlugifyNumbers:
    """Tests for numeric handling in slugs."""

    def test_numbers_preserved(self):
        assert slugify("Top 10 Songs") == "top-10-songs"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123def456") == "abc123def456"

    def test_numbers_with_punctuation(self):
        assert slugify("Price: $100.50") == "price-100-50"


class TestSlugifyPunctuationRemoval:
    """Tests ensuring punctuation is properly stripped."""

    def test_removes_exclamation(self):
        assert slugify("Wow!") == "wow"

    def test_removes_question_mark(self):
        assert slugify("Really?") == "really"

    def test_removes_apostrophe(self):
        assert slugify("It's fine") == "its-fine"

    def test_removes_quotes(self):
        assert slugify('He said "hello"') == "he-said-hello"

    def test_removes_parentheses(self):
        assert slugify("test (parenthetical) text") == "test-parenthetical-text"

    def test_removes_special_symbols(self):
        assert slugify("50% off!") == "50-off"

    def test_removes_slashes(self):
        assert slugify("this/that") == "thisthat"

    def test_removes_ampersand(self):
        assert slugify("rock & roll") == "rock-roll"


class TestSlugifyReturnType:
    """Tests to verify return type correctness."""

    def test_returns_string_for_valid_input(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicitly(self):
        result = slugify("")
        assert result is None
        assert type(result) is type(None)


class TestSlugifyIdempotency:
    """Tests to ensure repeated application of slugify is stable."""

    def test_slugify_twice_is_stable(self):
        first = slugify("Hello, World!")
        second = slugify(first)
        assert first == second

    def test_slugify_already_slugified_string(self):
        assert slugify("already-slugified-text") == "already-slugified-text"


class TestSlugifyCombinedOptions:
    """Tests combining multiple options together."""

    def test_separator_and_truncate_combined(self):
        result = slugify("hello wonderful world", separator="_", truncate=11)
        assert result == "hello_wonderful"

    def test_lowercase_false_and_ignore_combined(self):
        result = slugify("Foo@Bar", lowercase=False, ignore="@")
        assert result == "Foo@Bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello@World Test",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore="@"
        )
        assert result == "Hello@World_Test"

    def test_truncate_with_ignore_and_lowercase(self):
        result = slugify(
            "foo@bar baz qux",
            ignore="@",
            truncate=8,
            lowercase=True
        )
        assert result == "foo@bar"


class TestSlugifyEdgeCasesAdditional:
    """Additional edge cases for robustness."""

    def test_single_character_input(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character(self):
        assert slugify("!") is None

    def test_unicode_normalization_full_width(self):
        # Full-width characters should normalize via NFKC
        result = slugify("Ａ")  # full-width A
        assert result == "a"

    def test_long_repeated_words(self):
        result = slugify("test test test test")
        assert result == "test-test-test-test"

    def test_hyphenated_input_preserved_as_words(self):
        result = slugify("well-known-fact")
        assert result == "well-known-fact"

    def test_underscore_in_input_removed_by_default(self):
        result = slugify("hello_world")
        assert result == "helloworld"

    def test_mixed_case_with_numbers_and_symbols(self):
        result = slugify("ABC-123_def!")
        assert result == "abc-123def"

    def test_newline_only_input_returns_none(self):
        assert slugify("\n\n\n") is None

    def test_multiple_separators_collapse(self):
        result = slugify("foo---bar", separator="-")
        assert result == "foobar" or result == "foo-bar"

    def test_string_with_only_ignored_chars_and_punctuation(self):
        result = slugify("!!!", ignore="!")
        assert result is not None
        assert result == "!!!" or "!" in result


class TestSlugifyLoadTransliterationMap:
    """Tests for the module-level transliteration map loader."""

    def test_load_transliteration_map_reads_json(self, tmp_path):
        data = {"233": "e"}
        json_content = json.dumps(data)
        with patch("builtins.open", mock_open(read_data=json_content)):
            result = implementation._load_transliteration_map()
            assert result == data

    def test_translit_map_is_dict(self):
        assert isinstance(implementation._TRANSLIT_MAP, dict)