# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    # Prepare a minimal slugify_data.json for all tests
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "252": "u",       # ü
        "225": "a",       # á
        "241": "n",       # ñ
        "8217": "",       # ’ (apostrophe)
    }
    file_path = tmp_path_factory.mktemp("data").joinpath("slugify_data.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch the working directory so the implementation loads this file
    old_cwd = os.getcwd()
    os.chdir(str(file_path.parent))
    yield
    os.chdir(old_cwd)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("    ") is None

    def test_separator_with_multiple_characters(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_with_special_characters(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignored(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_accented_characters(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accented(self):
        # "Jürgen" => "jurgen"
        assert slugify("Jürgen") == "jurgen"

    def test_unicode_with_nonlatin_and_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_ignored_accented(self):
        # "Café" with ignore="é" => "café"
        assert slugify("Café", ignore="é") == "café"

    def test_unicode_with_multiple_ignored(self):
        # "Señor" with ignore=["ñ"] => "senor" (since ñ is mapped to n)
        assert slugify("Señor", ignore=["ñ"]) == "senor"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me maybe", truncate=10 => "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_smaller_than_first_word(self):
        # "hello world", truncate=2 => None (no word fits)
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_enough_for_one_word(self):
        # "hello world", truncate=5 => "hello"
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_separator(self):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 => "你好-shi"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好-shi"

class TestSlugifyIgnore:
    def test_ignore_single_character(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_characters(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_unicode_character(self):
        # "你好", ignore="你" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_separator_character(self):
        # "foo-bar", ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_with_truncate(self):
        # "foo! bar! baz!", ignore="!", truncate=9 => "foo!bar!"
        assert slugify("foo! bar! baz!", ignore="!", truncate=9) == "foo!bar!"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # "!!!", ignore="!" => "!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # "!!!", ignore="!", truncate=2 => "!!"
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_separator_is_empty_string(self):
        # "foo bar baz", separator="" => "foobarbaz"
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_space(self):
        # "foo bar", separator=" " => "foo bar"
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_ignore_is_empty_list(self):
        # "foo!bar", ignore=[] => "foobar"
        assert slugify("foo!bar", ignore=[]) == "foobar"

    def test_ignore_is_empty_string(self):
        # "foo!bar", ignore="" => "foobar"
        assert slugify("foo!bar", ignore="") == "foobar"

    def test_truncate_zero(self):
        # "foo bar", truncate=0 => None
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        # "foo bar", truncate=1 => None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_separator_longer_than_truncate(self):
        # "foo bar", separator="---", truncate=2 => None
        assert slugify("foo bar", separator="---", truncate=2) is None

class TestSlugifyInputValidation:
    def test_valid_utf8(self):
        # "Café" is valid UTF-8
        assert slugify("Café") == "cafe"

    def test_non_ascii_punctuation(self):
        # "foo—bar" (em dash) => "foo-bar"
        assert slugify("foo—bar") == "foo-bar"

    def test_mixed_punctuation_and_whitespace(self):
        # "foo,   bar! baz?" => "foo-bar-baz"
        assert slugify("foo,   bar! baz?") == "foo-bar-baz"