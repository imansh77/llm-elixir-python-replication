# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for testing
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "de",      # 的
    }

@pytest.fixture(autouse=True)
def mock_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_truncate_too_small(self):
        assert slugify("foo bar", truncate=1) is None

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_mixed_ascii(self):
        # "Hello 你好" => "Hello NiHao" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好 ShiJie" => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_and_ascii(self):
        # "你,好,foo", ignore=["你"] => "你 Hao foo" => "你-hao-foo"
        assert slugify("你,好,foo", ignore=["你"]) == "你-hao-foo"

    def test_unicode_with_non_transliterated(self):
        # "abc üöé" => "abc uoe"
        assert slugify("abc üöé") == "abc-uoe"

    def test_unicode_with_punctuation(self):
        # "你好, 世界!" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好, 世界!") == "nihao-shijie"

    def test_unicode_truncate(self):
        # "你好 世界", truncate=6 => "nihao"
        assert slugify("你好 世界", truncate=6) == "nihao"

    def test_unicode_truncate_word_boundary(self):
        # "你好 世界", truncate=7 => "nihao"
        assert slugify("你好 世界", truncate=7) == "nihao"

    def test_unicode_truncate_exact(self):
        # "你好 世界", truncate=11 => "nihao-shijie"
        assert slugify("你好 世界", truncate=11) == "nihao-shijie"

    def test_unicode_truncate_too_small(self):
        # "你好 世界", truncate=2 => None (no word fits)
        assert slugify("你好 世界", truncate=2) is None

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # "foo!bar", ignore=["!"] => "foo!bar"
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_ignore_multiple_chars(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_unicode_char(self):
        # "你好", ignore=["你"] => "你好"
        assert slugify("你好", ignore=["你"]) == "你好"

    def test_ignore_list_and_str_equivalence(self):
        # "foo!bar", ignore="!" (str, not list) => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_with_separator(self):
        # "foo! bar!", ignore=["!"], separator="_" => "foo!_bar!"
        assert slugify("foo! bar!", ignore=["!"], separator="_") == "foo!_bar!"

    def test_ignore_with_truncate(self):
        # "foo! bar! baz!", ignore=["!"], truncate=8 => "foo!_bar!"
        assert slugify("foo! bar! baz!", ignore=["!"], separator="_", truncate=8) == "foo!_bar!"

class TestSlugifyEdgeCases:
    def test_separator_is_empty_string(self):
        # "foo bar baz", separator="" => "foobarbaz"
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_space(self):
        # "foo bar baz", separator=" " => "foo bar baz"
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_special_char(self):
        # "foo bar", separator="*" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_input_with_numbers(self):
        # "foo 123 bar" => "foo-123-bar"
        assert slugify("foo 123 bar") == "foo-123-bar"

    def test_input_with_mixed_case_and_numbers(self):
        # "Foo123 Bar456" => "foo123-bar456"
        assert slugify("Foo123 Bar456") == "foo123-bar456"

    def test_input_with_only_ignored_chars(self):
        # "!!!", ignore=["!"] => "!!!"
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_input_with_only_ignored_and_spaces(self):
        # " ! ! ", ignore=["!"] => "!!!"
        assert slugify(" ! ! ", ignore=["!"]) == "!!!"

    def test_input_with_only_ignored_and_truncate(self):
        # "!!!", ignore=["!"], truncate=2 => "!!"
        assert slugify("!!!", ignore=["!"], truncate=2) == "!!"

    def test_input_with_only_ignored_and_truncate_too_small(self):
        # "!!!", ignore=["!"], truncate=0 => None
        assert slugify("!!!", ignore=["!"], truncate=0) is None

class TestSlugifyNormalization:
    def test_unicode_normalization(self):
        # "e\u0301" (e + combining acute) should become "e"
        assert slugify("e\u0301") == "e"

    def test_unicode_normalization_with_transliteration(self):
        # "\u00e9" (é) transliterated to "e"
        assert slugify("\u00e9") == "e"

    def test_unicode_normalization_with_ignored(self):
        # "\u00e9", ignore=["é"] => "é"
        assert slugify("\u00e9", ignore=["é"]) == "é"