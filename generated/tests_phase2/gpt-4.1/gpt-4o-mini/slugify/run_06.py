# test_slugify.py

import pytest
import json
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for common test cases
    return {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
    }

@pytest.fixture
def mock_transliteration_file(transliteration_data):
    # Patch open() to return transliteration_data as file content
    data_json = json.dumps(transliteration_data)
    with patch("builtins.open", mock_open(read_data=data_json)):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_transliteration_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_transliteration_file):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self, mock_transliteration_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self, mock_transliteration_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self, mock_transliteration_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self, mock_transliteration_file):
        # "call" is 4, "me" is 2, "maybe" is 5; with truncate=2, none fit
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact_word(self, mock_transliteration_file):
        # "call" is 4, so with truncate=4, only "call" fits
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_separator_counts(self, mock_transliteration_file):
        # "call" (4) + "-" (1) + "me" (2) = 7, so with truncate=7, "call-me"
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_leading_trailing_whitespace(self, mock_transliteration_file):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self, mock_transliteration_file):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self, mock_transliteration_file):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self, mock_transliteration_file):
        assert slugify("") is None

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_transliteration_file):
        # "你好" => "NiHao" (from transliteration_data), default lowercase and separator
        assert slugify("你好") == "nihao"

    def test_unicode_mixed_with_ascii(self, mock_transliteration_file):
        # "你好, world!" => "nihao-world"
        assert slugify("你好, world!") == "nihao-world"

    def test_unicode_with_ignored_characters(self, mock_transliteration_file):
        # "你好，世界", ignore=["你", "好"]
        # "你" and "好" are preserved, "，" is removed, "世界" => "ShiJie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_punctuation(self, mock_transliteration_file):
        # "foo.bar,baz", ignore=[".", ","]
        assert slugify("foo.bar,baz", ignore=[".", ","]) == "foo.bar,baz"

    def test_unicode_with_non_ascii_letters(self, mock_transliteration_file):
        # "Café Münchner" => "cafe-munchner"
        assert slugify("Café Münchner") == "cafe-munchner"

    def test_unicode_with_multiple_ignored(self, mock_transliteration_file):
        # "¡Hola, señor!" ignore=["¡", "ñ"]
        # "¡" and "ñ" preserved, "señor" -> "senor" but "ñ" preserved
        assert slugify("¡Hola, señor!", ignore=["¡", "ñ"]) == "¡hola-señor"

    def test_unicode_with_truncate(self, mock_transliteration_file):
        # "你好，世界", transliterates to "nihao-shijie" (length 12), truncate=6
        # Only "nihao" fits (5), so result is "nihao"
        assert slugify("你好，世界", truncate=6) == "nihao"

    def test_unicode_with_truncate_too_small(self, mock_transliteration_file):
        # "你好" => "nihao" (5), truncate=2, nothing fits
        assert slugify("你好", truncate=2) is None

class TestSlugifyIgnoreOption:
    def test_ignore_single_character(self, mock_transliteration_file):
        # "foo-bar", ignore=["-"], so "-" is preserved
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_ignore_list_of_characters(self, mock_transliteration_file):
        # "foo.bar,baz", ignore=[".", ","]
        assert slugify("foo.bar,baz", ignore=[".", ","]) == "foo.bar,baz"

    def test_ignore_string_of_characters(self, mock_transliteration_file):
        # "foo.bar,baz", ignore=".,"
        assert slugify("foo.bar,baz", ignore=".,") == "foo.bar,baz"

    def test_ignore_separator_character(self, mock_transliteration_file):
        # "foo-bar", separator="_", ignore=["-"], so "-" is preserved, "_" used for spaces
        assert slugify("foo - bar", separator="_", ignore=["-"]) == "foo_-_bar"

    def test_ignore_unicode_character(self, mock_transliteration_file):
        # "你好", ignore=["你"], so "你" is preserved, "好" transliterated
        assert slugify("你好", ignore=["你"]) == "你hao"

class TestSlugifySeparator:
    def test_custom_separator(self, mock_transliteration_file):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multiple_characters(self, mock_transliteration_file):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_empty_string(self, mock_transliteration_file):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_strip_leading_trailing(self, mock_transliteration_file):
        assert slugify("  foo  bar  ", separator="_") == "foo_bar"

    def test_separator_collapse_repeats(self, mock_transliteration_file):
        # Input with multiple spaces, should not produce repeated separators
        assert slugify("foo    bar   baz", separator="-") == "foo-bar-baz"

class TestSlugifyEdgeCases:
    def test_only_spaces(self, mock_transliteration_file):
        assert slugify("     ") is None

    def test_only_ignored_characters(self, mock_transliteration_file):
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_spaces(self, mock_transliteration_file):
        assert slugify("! ! !", ignore=["!"]) == "!!!"

    def test_separator_in_ignore(self, mock_transliteration_file):
        # If separator is in ignore, both can appear
        assert slugify("foo-bar", separator="_", ignore=["-"]) == "foo-bar"

    def test_truncate_with_separator(self, mock_transliteration_file):
        # "foo bar baz", truncate=7, "foo-bar" (3+1+3=7)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_no_words_fitting(self, mock_transliteration_file):
        # "foo bar", truncate=1, none fit
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_exact_fit(self, mock_transliteration_file):
        # "foo bar", truncate=3, "foo" fits
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator_and_ignore(self, mock_transliteration_file):
        # "foo-bar baz", separator="_", ignore=["-"], truncate=8
        # "foo-bar" (7), "baz" (3), so only "foo-bar" fits
        assert slugify("foo-bar baz", separator="_", ignore=["-"], truncate=7) == "foo-bar"

class TestSlugifyInputValidation:
    def test_utf8_input(self, mock_transliteration_file):
        # "Café" with é (U+00E9)
        assert slugify("Café") == "cafe"

    def test_non_utf8_input(self, mock_transliteration_file):
        # Should not raise, as input is always str in Python 3
        assert slugify("naïve façade") == "naive-facade"