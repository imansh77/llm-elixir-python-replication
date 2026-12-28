# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for common test cases
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "de",      # 的
        "8217": "'",        # ’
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

    def test_ascii_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_punctuation_only(self):
        assert slugify("!!!") is None

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_leading_trailing_separator(self):
        assert slugify("  foo  bar  ") == "foo-bar"

    def test_ascii_repeated_separator(self):
        assert slugify("foo   bar---baz") == "foo-bar-baz"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" -> "nihao"
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" -> "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_mixed_ascii(self):
        # "Hello 你好" => "Hello NiHao" -> "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_punctuation(self):
        # "foo—bar", ignore=["—"] => "foo—bar"
        assert slugify("foo—bar", ignore=["—"]) == "foo—bar"

    def test_unicode_with_non_ascii_ignored(self):
        # "föö bär", ignore=["ö"] => "föo-bar"
        assert slugify("föö bär", ignore=["ö"]) == "föo-bar"

    def test_unicode_with_combining_marks(self):
        # "Café" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_ignored(self):
        # "你好，世界", ignore=["你", "好", "，"] => "你好世界"
        assert slugify("你好，世界", ignore=["你", "好", "，"]) == "你好世界"

    def test_unicode_with_separator_and_truncate(self):
        # "你好 世界", truncate=6 => "nihao"
        assert slugify("你好 世界", truncate=6) == "nihao"

    def test_unicode_with_separator_and_truncate_word_boundary(self):
        # "你好 世界", truncate=7 => "nihao"
        assert slugify("你好 世界", truncate=7) == "nihao"

    def test_unicode_with_separator_and_truncate_include_second_word(self):
        # "你好 世界", truncate=10 => "nihao-shijie"
        assert slugify("你好 世界", truncate=10) == "nihao-shijie"

class TestSlugifyOptions:
    def test_custom_separator(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_strip(self):
        assert slugify(" foo ", separator="_") == "foo"

    def test_separator_repeated(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"

    def test_ignore_single_char(self):
        assert slugify("foo.bar", ignore=".") == "foo.bar"

    def test_ignore_list(self):
        assert slugify("foo.bar,baz", ignore=[".", ","]) == "foo.bar,baz"

    def test_ignore_and_separator(self):
        assert slugify("foo, bar", ignore=",", separator="_") == "foo,_bar"

    def test_ignore_separator_char(self):
        # If separator is '_', and '_' is in ignore, it should be preserved
        assert slugify("foo_bar", ignore="_", separator="_") == "foo_bar"

    def test_truncate_with_separator(self):
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_with_separator_and_ignore(self):
        assert slugify("foo, bar, baz", truncate=8, ignore=",") == "foo,bar"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        assert slugify("foo bar", truncate=-1) is None

    def test_truncate_exact_word(self):
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_exact_word_with_separator(self):
        assert slugify("foo bar", truncate=4) == "foo"

    def test_truncate_partial_word(self):
        assert slugify("foo bar", truncate=2) is None

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_spaces(self):
        assert slugify("  !!!  ", ignore=["!"]) == "!!!"

    def test_only_ignored_and_punctuation(self):
        assert slugify("!!!???", ignore=["!", "?"]) == "!!!???"

    def test_separator_in_input(self):
        assert slugify("foo-bar-baz") == "foo-bar-baz"

    def test_separator_and_ignored_overlap(self):
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_unicode_and_ascii_and_ignored(self):
        # "你好, world!", ignore=["你", "!"] => "你hao-world!"
        assert slugify("你好, world!", ignore=["你", "!"]) == "你hao-world!"

    def test_unicode_with_non_transliterated(self):
        # "abc ☃ xyz" (no mapping for ☃) => "abc-xyz"
        assert slugify("abc ☃ xyz") == "abc-xyz"

    def test_unicode_with_partial_transliteration(self):
        # "你abc" => "niabc"
        assert slugify("你abc") == "niabc"

    def test_unicode_with_no_valid_slug(self):
        # Only non-mapped, non-alnum, non-ignored
        assert slugify("☃☃☃") is None

    def test_unicode_with_ignored_and_no_valid_slug(self):
        # Only ignored chars
        assert slugify("☃☃", ignore=["☃"]) == "☃☃"