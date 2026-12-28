import json
import os
import pytest
from unittest.mock import patch, mock_open

# Ensure a slugify_data.json exists in the working directory for the
# implementation module to load at import time. We create a minimal
# transliteration map covering the codepoints used in the examples.
_SLUGIFY_DATA = {
    "20320": "ni ",
    "22909": "hao ",
    "19990": "shi ",
    "30028": "jie ",
    "233": "e"
}

_DATA_FILE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "slugify_data.json"
)


@pytest.fixture(scope="module", autouse=True)
def ensure_slugify_data_file():
    """Ensure slugify_data.json exists before importing implementation."""
    created = False
    if not os.path.exists(_DATA_FILE_PATH):
        with open(_DATA_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(_SLUGIFY_DATA, f)
        created = True
    yield
    if created:
        try:
            os.remove(_DATA_FILE_PATH)
        except OSError:
            pass


@pytest.fixture(scope="module")
def slugify_func(ensure_slugify_data_file):
    from implementation import slugify
    return slugify


class TestSlugifyBasic:
    def test_simple_sentence(self, slugify_func):
        assert slugify_func("Hello, World!") == "hello-world"

    def test_empty_separator(self, slugify_func):
        assert slugify_func("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self, slugify_func):
        assert slugify_func("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self, slugify_func):
        assert slugify_func("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self, slugify_func):
        result = slugify_func("foo bar")
        assert result == "foo-bar"

    def test_default_lowercase_true(self, slugify_func):
        assert slugify_func("FOO BAR") == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self, slugify_func):
        assert slugify_func("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self, slugify_func):
        assert slugify_func("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self, slugify_func):
        assert slugify_func("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self, slugify_func):
        assert slugify_func("   ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self, slugify_func):
        assert slugify_func("") is None

    def test_punctuation_only_returns_none(self, slugify_func):
        assert slugify_func("!!!???...") is None

    def test_single_word(self, slugify_func):
        assert slugify_func("hello") == "hello"

    def test_numbers_preserved(self, slugify_func):
        assert slugify_func("abc123 def456") == "abc123-def456"

    def test_mixed_alphanumeric_punctuation(self, slugify_func):
        assert slugify_func("foo-bar_baz") == "foo-bar-baz"

    def test_underscore_removed_as_punctuation(self, slugify_func):
        result = slugify_func("hello_world")
        assert result == "hello-world"


class TestSlugifySeparator:
    def test_custom_separator_underscore(self, slugify_func):
        assert slugify_func("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self, slugify_func):
        assert slugify_func("hello world", separator="__") == "hello__world"

    def test_empty_separator_raises(self, slugify_func):
        with pytest.raises(ValueError):
            slugify_func("hello world", separator="")

    def test_non_string_separator_raises(self, slugify_func):
        with pytest.raises(ValueError):
            slugify_func("hello world", separator=123)


class TestSlugifyLowercase:
    def test_lowercase_false_preserves_case(self, slugify_func):
        assert slugify_func("HELLO World", lowercase=False) == "HELLO-World"

    def test_lowercase_true_default(self, slugify_func):
        assert slugify_func("HELLO World") == "hello-world"

    def test_lowercase_true_explicit(self, slugify_func):
        assert slugify_func("HELLO World", lowercase=True) == "hello-world"


class TestSlugifyTruncate:
    def test_truncate_fits_exact_word_boundary(self, slugify_func):
        result = slugify_func("call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_no_truncation_needed(self, slugify_func):
        assert slugify_func("hi there", truncate=100) == "hi-there"

    def test_truncate_very_small_value_returns_none_or_short(self, slugify_func):
        result = slugify_func("hello world", truncate=1)
        # No word fits within length 1 except possibly none
        assert result is None or len(result) <= 1

    def test_truncate_value_two(self, slugify_func):
        result = slugify_func("ab cd ef", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_negative_raises(self, slugify_func):
        with pytest.raises(ValueError):
            slugify_func("hello world", truncate=-5)

    def test_truncate_zero_raises(self, slugify_func):
        with pytest.raises(ValueError):
            slugify_func("hello world", truncate=0)

    def test_truncate_non_int_raises(self, slugify_func):
        with pytest.raises(ValueError):
            slugify_func("hello world", truncate="10")

    def test_truncate_exact_length_match(self, slugify_func):
        result = slugify_func("foo bar", truncate=7)
        assert result == "foo-bar"

    def test_truncate_partial_word_excluded(self, slugify_func):
        result = slugify_func("foo barbaz", truncate=5)
        assert result == "foo"


class TestSlugifyIgnore:
    def test_ignore_string_single_char(self, slugify_func):
        result = slugify_func("foo_bar", ignore="_")
        assert result == "foo_bar"

    def test_ignore_list_of_chars(self, slugify_func):
        result = slugify_func("foo_bar-baz", ignore=["_", "-"])
        assert "_" in result
        assert "-" in result

    def test_ignore_none_default(self, slugify_func):
        result = slugify_func("foo_bar")
        assert "_" not in result

    def test_ignore_unicode_chars(self, slugify_func):
        result = slugify_func("你好，世界", ignore=["你", "好"])
        assert result.startswith("你好")

    def test_ignore_invalid_type_raises(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func("foo bar", ignore=123)


class TestSlugifyUnicode:
    def test_chinese_transliteration(self, slugify_func):
        result = slugify_func("你好")
        assert result == "ni-hao"

    def test_chinese_with_ignore(self, slugify_func):
        result = slugify_func("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_accented_char_transliteration(self, slugify_func):
        result = slugify_func("café")
        assert result == "cafe"

    def test_mixed_language_input(self, slugify_func):
        result = slugify_func("你好 world")
        assert "world" in result


class TestSlugifyTypeValidation:
    def test_non_string_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(12345)

    def test_none_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(None)

    def test_list_input_raises_type_error(self, slugify_func):
        with pytest.raises(TypeError):
            slugify_func(["hello", "world"])


class TestSlugifyCombinedOptions:
    def test_all_options_together(self, slugify_func):
        result = slugify_func(
            "  Hello, World! 你好  ",
            separator="_",
            lowercase=False,
            truncate=50,
            ignore=["你", "好"],
        )
        assert result is not None
        assert "_" in result or result.isalnum()

    def test_separator_and_truncate(self, slugify_func):
        result = slugify_func("one two three four", separator="+", truncate=11)
        assert result is not None
        assert len(result) <= 11
        assert "+" in result or result.isalnum()

    def test_lowercase_and_ignore(self, slugify_func):
        result = slugify_func("Hello_World", lowercase=True, ignore="_")
        assert result == "hello_world"


class TestSlugifyReturnType:
    def test_returns_string_on_success(self, slugify_func):
        result = slugify_func("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self, slugify_func):
        result = slugify_func("!!!")
        assert result is None

    def test_no_leading_trailing_separator(self, slugify_func):
        result = slugify_func("  foo bar  ")
        assert not result.startswith("-")
        assert not result.endswith("-")