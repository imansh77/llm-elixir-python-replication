# test_slugify.py

import os
import json
import pytest
from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    # Minimal transliteration data for test coverage
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "25240": "de",    # 的
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield

class TestSlugifyBasic:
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

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_separator_multi_character(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from test fixture), then lowercased and separated
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_list_and_ascii(self):
        # ignore ["你"], so "你好, Adam!" => "你-hao-adam"
        assert slugify("你好, Adam!", ignore=["你"]) == "你-hao-adam"

    def test_unicode_with_ignored_str(self):
        # ignore "你", so "你好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_with_non_transliterated_char(self):
        # "ü" (codepoint 252) => "u"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_transliterations(self):
        # "é" (233) => "e", "ö" (246) => "o"
        assert slugify("Café Mönch") == "cafe-monch"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call-me" is 7 chars, truncate=7
        assert slugify("Call me", truncate=7) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        # "hello-world", truncate=2, no word fits
        assert slugify("hello world", truncate=2) == ""

    def test_truncate_shorter_than_any_word_returns_none(self):
        # "foo bar", truncate=1, no word fits, returns None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_cuts_at_word_boundary(self):
        # "call-me-maybe", truncate=10, "call-me" (7), "maybe" (5) would exceed
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_with_custom_separator(self):
        # "foo_bar_baz", truncate=7, "foo_bar" (7)
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self):
        # "你好世界" => "ni-hao-shi-jie", truncate=5, only "ni-hao" (5)
        assert slugify("你好世界", truncate=5) == "ni-hao"

    def test_truncate_with_ignored_characters(self):
        # "你好世界", ignore=["你"], so "你好-shi-jie", truncate=3, only "你好"
        assert slugify("你好世界", ignore=["你"], truncate=3) == "你好"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore="," so "foo,bar" => "foo,bar"
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list_of_punctuation(self):
        # ignore=[",", "!"], so "foo, bar!" => "foo,bar!"
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,bar!"

    def test_ignore_unicode_and_ascii(self):
        # ignore=["你", ","], so "你好, world!" => "你-hao,world"
        assert slugify("你好, world!", ignore=["你", ","]) == "你-hao,world"

    def test_ignore_separator_character(self):
        # ignore=["-"], so "foo-bar" => "foo-bar"
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_ignore_space(self):
        # ignore=[" "], so spaces are preserved, but replaced by separator after
        assert slugify("foo bar", ignore=[" "]) == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # input is all ignored, should return the input
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_and_whitespace(self):
        # input is "!! !!", ignore="!", should return "!!-!!"
        assert slugify("!! !!", ignore="!") == "!!-!!"

    def test_separator_is_empty_string(self):
        # "foo bar baz", separator="", should join as "foobarbaz"
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_punctuation(self):
        # "foo bar", separator=".", should join as "foo.bar"
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_input_with_tabs_and_newlines(self):
        # "foo\tbar\nbaz" => "foo-bar-baz"
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_with_mixed_whitespace(self):
        # "foo \t\n bar" => "foo-bar"
        assert slugify("foo \t\n bar") == "foo-bar"

    def test_input_with_only_ignored_and_spaces_returns_ignored(self):
        # "  !!  ", ignore="!", should return "!!"
        assert slugify("  !!  ", ignore="!") == "!!"

    def test_input_with_only_ignored_and_spaces_returns_none_if_empty(self):
        # "   ", ignore="!", should return None
        assert slugify("   ", ignore="!") is None

class TestSlugifyOutputType:
    def test_output_type_is_str(self):
        result = slugify("foo bar")
        assert isinstance(result, str)

    def test_output_type_is_none(self):
        assert slugify("!!!") is None