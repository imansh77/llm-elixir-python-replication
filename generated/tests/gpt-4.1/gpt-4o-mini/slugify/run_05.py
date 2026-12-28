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

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "nihao-world"
        assert slugify("你好, world!") == "nihao-world"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_ignored(self):
        # "你好，世界", ignore=["你"] => "你hao-shi-jie"
        assert slugify("你好，世界", ignore=["你"]) == "你hao-shi-jie"

    def test_unicode_with_non_transliterated(self):
        # "abc ü ö" => "abc-u-o"
        assert slugify("abc ü ö") == "abc-u-o"

    def test_unicode_with_combining_marks(self):
        # "é" (e + combining acute) should normalize to "e"
        assert slugify("e\u0301") == "e"

    def test_unicode_with_multiple_ignored(self):
        # "你好，世界", ignore=["你", "好", "世"] => "你好-jie"
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好-jie"

    def test_unicode_with_custom_separator(self):
        # "你好 世界" => "nihao_world"
        assert slugify("你好 世界", separator="_") == "nihao_shijie"

    def test_unicode_truncate(self):
        # "你好 世界" => "nihao-shijie", truncate=6 => "nihao"
        assert slugify("你好 世界", truncate=6) == "nihao"

    def test_unicode_truncate_word_boundary(self):
        # "你好 世界 peace" => "nihao-shijie-peace", truncate=12 => "nihao-shijie"
        assert slugify("你好 世界 peace", truncate=12) == "nihao-shijie"

class TestSlugifyIgnoreOption:
    def test_ignore_single_character(self):
        # "foo!bar", ignore=["!"] => "foo!bar"
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_ignore_multiple_characters(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_string(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_unicode_character(self):
        # "你好", ignore=["你"] => "你hao"
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_separator_character(self):
        # "foo-bar", ignore=["-"] => "foo-bar"
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_ignore_space(self):
        # "foo bar", ignore=[" "] => "foo bar"
        assert slugify("foo bar", ignore=[" "]) == "foo bar"

class TestSlugifySeparator:
    def test_separator_empty_string(self):
        # "foo bar baz", separator="" => "foobarbaz"
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_underscore(self):
        # "foo bar", separator="_" => "foo_bar"
        assert slugify("foo bar", separator="_") == "foo_bar"

    def test_separator_multi_character(self):
        # "foo bar", separator="--" => "foo--bar"
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_with_truncate(self):
        # "foo bar baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

class TestSlugifyEdgeCases:
    def test_truncate_smaller_than_first_word(self):
        # "foobar", truncate=2 => None
        assert slugify("foobar", truncate=2) is None

    def test_truncate_exact_first_word(self):
        # "foobar", truncate=6 => "foobar"
        assert slugify("foobar", truncate=6) == "foobar"

    def test_truncate_zero(self):
        # "foo bar", truncate=0 => None
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # "foo bar", truncate=-1 => None
        assert slugify("foo bar", truncate=-1) is None

    def test_all_ignored(self):
        # "!!!", ignore=["!"] => "!!!"
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_and_truncate(self):
        # "!!!", ignore=["!"], truncate=2 => "!!"
        assert slugify("!!!", ignore=["!"], truncate=2) == "!!"

    def test_input_with_tabs_and_newlines(self):
        # "foo\tbar\nbaz" => "foo-bar-baz"
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_with_mixed_whitespace(self):
        # "foo \t  bar\nbaz" => "foo-bar-baz"
        assert slugify("foo \t  bar\nbaz") == "foo-bar-baz"

    def test_input_with_leading_trailing_separator(self):
        # " foo bar " => "foo-bar"
        assert slugify(" foo bar ") == "foo-bar"

    def test_input_with_multiple_separators(self):
        # "foo  bar   baz" => "foo-bar-baz"
        assert slugify("foo  bar   baz") == "foo-bar-baz"