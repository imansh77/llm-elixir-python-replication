# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for test coverage
    return {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "8217": "'",      # ’ (apostrophe)
    }

@pytest.fixture(autouse=True)
def patch_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        # "call-me" is 7, "maybe" is 5, so only "call-me" fits in 7+1+5=13, but truncate=7 only "call" fits
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_zero(self):
        assert slugify("Call me maybe", truncate=0) is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_multiple(self):
        assert slugify("foo---bar", separator="-") == "foo-bar"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_transliteration_with_ignore(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_transliteration_with_ignore_and_separator(self):
        # "你好，世界", ignore ["你", "好"], separator="_" => "你好_shijie"
        assert slugify("你好，世界", ignore=["你", "好"], separator="_") == "你好_shijie"

    def test_unicode_with_accented_characters(self):
        # "Café" => "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_transliterations(self):
        # "你好 世界" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_apostrophe_in_ignore(self):
        # "L’été d’Adam", ignore ["’"] => "lete-d’adam"
        assert slugify("L’été d’Adam", ignore=["’"]) == "lete-d’adam"

    def test_unicode_with_apostrophe_not_ignored(self):
        # "L’été d’Adam" => "lete-dadam"
        assert slugify("L’été d’Adam") == "lete-dadam"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # Only ignored chars, should return them as is
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_characters_and_spaces(self):
        # Only ignored chars and spaces, should return them as is (spaces replaced by separator)
        assert slugify("! ! !", ignore=["!"]) == "!!!"

    def test_ignored_and_non_ignored_punctuation(self):
        # "foo!bar?baz", ignore ["!"] => "foo!barbaz"
        assert slugify("foo!bar?baz", ignore=["!"]) == "foo!barbaz"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it should be preserved as is
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_separator_is_space(self):
        # Separator is space, so "foo bar" => "foo bar"
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_multi_char(self):
        # Separator is "__", so "foo bar" => "foo__bar"
        assert slugify("foo bar", separator="__") == "foo__bar"

    def test_truncate_with_separator(self):
        # "foo bar baz", truncate=7, separator="_" => "foo_bar"
        assert slugify("foo bar baz", truncate=7, separator="_") == "foo_bar"

    def test_truncate_with_no_word_fitting(self):
        # "longword", truncate=3 => None
        assert slugify("longword", truncate=3) is None

    def test_truncate_with_ignore(self):
        # "你好 世界", ignore=["你"], truncate=5 => "你-shi"
        assert slugify("你好 世界", ignore=["你"], truncate=5) == "你-shi"

    def test_truncate_with_ignore_and_separator(self):
        # "你好 世界", ignore=["你"], truncate=6, separator="_" => "你_shi"
        assert slugify("你好 世界", ignore=["你"], truncate=6, separator="_") == "你_shi"

class TestSlugifyInputValidation:
    def test_non_ascii_letters(self):
        # "façade" => "facade"
        assert slugify("façade") == "facade"

    def test_mixed_language(self):
        # "Hello 你好" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_mixed_language_with_ignore(self):
        # "Hello 你好", ignore=["你"] => "hello-你hao"
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你hao"

    def test_mixed_language_with_truncate(self):
        # "Hello 你好 世界", truncate=10 => "hello-nihao"
        assert slugify("Hello 你好 世界", truncate=10) == "hello-nihao"

    def test_mixed_language_with_truncate_and_separator(self):
        # "Hello 你好 世界", truncate=12, separator="_" => "hello_nihao"
        assert slugify("Hello 你好 世界", truncate=12, separator="_") == "hello_nihao"

class TestSlugifySeparatorBehavior:
    def test_multiple_separators_collapsed(self):
        # "foo---bar" => "foo-bar"
        assert slugify("foo---bar") == "foo-bar"

    def test_leading_trailing_separator_trimmed(self):
        # "---foo bar---" => "foo-bar"
        assert slugify("---foo bar---") == "foo-bar"

    def test_separator_not_alphanumeric(self):
        # "foo bar", separator="*" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_is_digit(self):
        # "foo bar", separator="1" => "foo1bar"
        assert slugify("foo bar", separator="1") == "foo1bar"

    def test_separator_is_unicode(self):
        # "foo bar", separator="✓" => "foo✓bar"
        assert slugify("foo bar", separator="✓") == "foo✓bar"