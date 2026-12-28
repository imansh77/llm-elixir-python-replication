"""
Comprehensive pytest test cases for the slugify implementation.

These tests assume:
- The implementation is located in 'implementation.py' in the same directory.
- A 'slugify_data.json' file exists in the working directory as described
  in the specification (used for transliteration lookups). If it is not
  present, the implementation falls back gracefully (no transliteration).
"""

import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a minimal slugify_data.json exists for tests that rely on
    transliteration behavior (e.g., Chinese characters). If a file already
    exists, leave it untouched; otherwise create one and clean it up after
    the test session.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "slugify_data.json")
    created = False

    if not os.path.exists(data_path):
        # Minimal transliteration data covering examples from spec.
        data = {
            "20320": "ni ",   # 你
            "22909": "hao ",  # 好
            "19990": "shi ",  # 世
            "30028": "jie ",  # 界
            "233": "e"        # é
        }
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield

    if created and os.path.exists(data_path):
        os.remove(data_path)


class TestSlugifyBasic:
    """Basic happy-path tests based on specification examples."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_custom_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_chinese_with_ignore_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"


class TestSlugifyWhitespace:
    """Tests for whitespace handling."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None


class TestSlugifyPunctuationOnly:
    """Edge cases where input contains only invalid or punctuation characters."""

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_mixed_punctuation_and_spaces_returns_none(self):
        assert slugify("   !!!   ...   ") is None


class TestSlugifySeparatorOptions:
    """Tests for various separator configurations."""

    def test_default_separator_is_hyphen(self):
        assert slugify("hello world") == "hello-world"

    def test_underscore_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_multi_character_separator(self):
        result = slugify("hello world", separator="--")
        assert result == "hello--world"

    def test_empty_separator_joins_words(self):
        assert slugify("hello world foo", separator="") == "helloworldfoo"


class TestSlugifyLowercaseOption:
    """Tests for casing behavior."""

    def test_default_lowercases_result(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_lowercase_true_explicit(self):
        assert slugify("MiXeD CaSe", lowercase=True) == "mixed-case"


class TestSlugifyTruncateOption:
    """Tests for the truncate option and edge cases."""

    def test_truncate_removes_partial_words(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_exact_length_word_boundary(self):
        result = slugify("hello world", truncate=5)
        assert result == "hello"

    def test_truncate_very_small_value_may_return_none(self):
        # With extremely small truncate values, no full word may fit.
        result = slugify("hello world", truncate=1)
        # Result should either be None or a very short valid slug.
        assert result is None or len(result) <= 1

    def test_truncate_zero_returns_none(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_larger_than_string_returns_full_slug(self):
        result = slugify("hello world", truncate=100)
        assert result == "hello-world"

    def test_truncate_does_not_break_words_mid_way_when_possible(self):
        result = slugify("foo bar baz", truncate=7)
        # Should include as many whole words as fit without breaking words
        assert result in ("foo-bar", "foo")


class TestSlugifyIgnoreOption:
    """Tests for the ignore option preserving specified characters."""

    def test_ignore_list_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你好" in result

    def test_ignore_string_argument(self):
        # ignore can also be a string of characters
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_with_punctuation_character(self):
        result = slugify("hello!world", ignore="!")
        assert result == "hello!world"

    def test_ignore_empty_list_behaves_like_default(self):
        result = slugify("hello, world!", ignore=[])
        assert result == "hello-world"


class TestSlugifyUnicodeTransliteration:
    """Tests around Unicode transliteration using slugify_data.json."""

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character_transliteration(self):
        # é (codepoint 233) should transliterate to 'e' per fixture data.
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"


class TestSlugifyTypeValidation:
    """Tests ensuring proper handling of invalid input types."""

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])


class TestSlugifyMiscellaneous:
    """Additional miscellaneous and edge-case tests."""

    def test_numbers_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_single_character(self):
        assert slugify("A") == "a"

    def test_already_slug_format(self):
        assert slugify("already-a-slug") == "already-a-slug"

    def test_special_characters_removed(self):
        assert slugify("100% Sure!") == "100-sure"

    def test_multiple_consecutive_punctuation(self):
        assert slugify("wow...amazing!!!") == "wow-amazing"

    def test_slug_does_not_start_or_end_with_separator(self):
        result = slugify("-hello world-")
        assert not result.startswith("-")
        assert not result.endswith("-")

    def test_apostrophes_removed(self):
        assert slugify("it's a test") == "its-a-test"

    def test_numbers_only_input(self):
        assert slugify("12345") == "12345"

    def test_mixed_case_with_numbers(self):
        assert slugify("Number42IsGreat") == "number42isgreat"