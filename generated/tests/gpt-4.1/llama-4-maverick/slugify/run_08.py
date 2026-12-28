# test_slugify.py

import pytest
import json
import builtins
from unittest.mock import patch, mock_open

import implementation
from implementation import slugify

# Minimal transliteration data for test coverage
TRANSLITERATION_FIXTURE = {
    "20320": "Ni",    # 你
    "22909": "Hao",   # 好
    "19990": "Shi",   # 世
    "30028": "Jie",   # 界
    "233": "e",       # é
    "252": "u",       # ü
}

@pytest.fixture(autouse=True)
def patch_transliteration_data(monkeypatch):
    # Patch the TRANSLITERATION_DATA in the implementation module
    monkeypatch.setattr(implementation, "TRANSLITERATION_DATA", TRANSLITERATION_FIXTURE)
    yield

class TestSlugifyBasicBehavior:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_only_whitespace_returns_none(self):
        assert slugify("    ") is None

    def test_separator_with_special_characters(self):
        assert slugify("foo bar", separator="__") == "foo__bar"

    def test_separator_is_removed_if_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignored_characters(self):
        # Ignore 你 and 好, but transliterate others
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_transliteration(self):
        # Only 你 is in the map, 好 is not ignored, so transliterated
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_unicode_with_combining_diacritics(self):
        # é (233) -> e, ü (252) -> u
        assert slugify("Café über") == "cafe-uber"

    def test_unicode_with_non_mapped_characters(self):
        # Characters not in the map are left as is (if alphanumeric)
        assert slugify("abcΩ") == "abc"

class TestSlugifyIgnoreOption:
    def test_ignore_single_character_string(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list_of_characters(self):
        # Ignore comma and exclamation
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,bar!"

    def test_ignore_unicode_character(self):
        # Ignore 你, transliterate 好
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_separator_character(self):
        # Ignore dash, so it is preserved
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_with_custom_separator(self):
        # Ignore underscore, use underscore as separator
        assert slugify("foo_bar baz", separator="_", ignore="_") == "foo_bar_baz"

class TestSlugifyTruncateOption:
    def test_truncate_exact_fit(self):
        # "call-me" is 7, "maybe" would exceed 10
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_smaller_than_first_word(self):
        # "hello" is 5, truncate=2, so nothing fits
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_fits_one_word(self):
        # "hello" is 5, truncate=5
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_separator(self):
        # "foo-bar" is 7, "baz" would exceed 8
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo_bar" is 7, "baz" would exceed 8
        assert slugify("foo bar baz", separator="_", truncate=8) == "foo_bar"

    def test_truncate_with_ignored_characters(self):
        # "你-hao" is 6, truncate=6
        assert slugify("你好", truncate=6) == "ni-hao"

    def test_truncate_with_no_words_fitting(self):
        # All words are longer than truncate
        assert slugify("supercalifragilisticexpialidocious", truncate=2) is None

class TestSlugifyInputValidation:
    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_ignore_as_non_string_or_list(self):
        # ignore as int should raise TypeError in set(ignore or [])
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifySeparatorEdgeCases:
    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_unicode(self):
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_separator_is_punctuation(self):
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_multi_character(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

class TestSlugifyOutputConstraints:
    def test_output_contains_only_alphanumerics_and_separator(self):
        result = slugify("foo!@# bar$%^ baz&*()")
        assert result == "foo-bar-baz"
        assert all(c.isalnum() or c == "-" for c in result)

    def test_output_with_ignored_punctuation(self):
        result = slugify("foo! bar?", ignore=["!", "?"])
        assert result == "foo!bar?"

    def test_output_with_ignored_and_separator(self):
        result = slugify("foo-bar_baz", ignore=["-", "_"])
        assert result == "foo-bar_baz"

class TestSlugifyMixedLanguage:
    def test_mixed_language_transliteration(self):
        # "你好 world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_mixed_language_with_ignored(self):
        # Ignore "你", transliterate "好", keep "world"
        assert slugify("你好 world", ignore="你") == "你-hao-world"

    def test_mixed_language_with_truncate(self):
        # "ni-hao-world" is 12, truncate=8 -> "ni-hao"
        assert slugify("你好 world", truncate=8) == "ni-hao"

class TestSlugifyNormalization:
    def test_normalization_removes_accents(self):
        assert slugify("Crème brûlée") == "creme-brulee"

    def test_normalization_with_ignored_accented(self):
        # Ignore "é", so it is preserved
        assert slugify("Café", ignore="é") == "café"

    def test_normalization_with_multiple_accents(self):
        assert slugify("fiancée naïve") == "fiancee-naive"