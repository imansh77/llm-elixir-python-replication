# test_slugify.py

import json
import os
import pytest
from unittest import mock
from pathlib import Path

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a temporary slugify_data.json file in the working directory
    with a representative transliteration mapping.
    """
    data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "",         # ’ (apostrophe)
        "8216": "",         # ‘
        "8211": "-",        # – (en dash)
        "8212": "-",        # — (em dash)
    }
    file_path = tmp_path / "slugify_data.json"
    file_path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    yield
    # Cleanup handled by tmp_path fixture

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_only_punctuation_returns_none(self):
        assert slugify("!!!...,,,") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_only_whitespace_returns_none(self):
        assert slugify("    ") is None

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from slugify_data.json), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "nihao-world"
        assert slugify("你好, world!") == "nihao-world"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        # 你 and 好 are preserved, 世 and 界 are transliterated
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_partial_transliteration(self):
        # "你好éü" => "nihaoeu"
        assert slugify("你好éü") == "nihaoeu"

    def test_unicode_with_unmapped_char(self):
        # "你好🌟" (star not in map) => "nihao"
        assert slugify("你好🌟") == "nihao"

    def test_unicode_with_dash_in_transliteration(self):
        # "foo–bar" (en dash) => "foo-bar"
        assert slugify("foo–bar") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me maybe", truncate=13 ("call-me-maybe")
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        # "call me maybe", truncate=10 ("call-me")
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "call me maybe", truncate=2 (no word fits)
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "call me maybe", truncate=4 ("call")
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_with_separator(self):
        # "foo bar baz", separator="_", truncate=7 ("foo_bar")
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self):
        # "你好世界", transliterates to "nihaoshijie", truncate=4 ("niha")
        assert slugify("你好世界", truncate=4) == "niha"

    def test_truncate_with_ignored_chars(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 ("你好-shi")
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好-shi"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # "foo!bar?baz", ignore="!" => "foo!barbaz"
        assert slugify("foo!bar?baz", ignore="!") == "foo!barbaz"

    def test_ignore_multiple_chars(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_unicode_char(self):
        # "你好，世界", ignore="界" => "nihao-shi界"
        assert slugify("你好，世界", ignore="界") == "nihao-shi界"

    def test_ignore_separator_char(self):
        # "foo-bar-baz", ignore="-" => "foo-bar-baz"
        assert slugify("foo-bar-baz", ignore="-") == "foo-bar-baz"

    def test_ignore_with_custom_separator(self):
        # "foo bar baz", separator="_", ignore="b" => "foo_bbar_baz"
        assert slugify("foo bar baz", separator="_", ignore="b") == "foo_bbar_baz"

    def test_ignore_with_truncate(self):
        # "foo! bar! baz!", ignore="!", truncate=7 => "foo!_bar!"
        assert slugify("foo! bar! baz!", ignore="!", truncate=7) == "foo!_bar!"

class TestSlugifyEdgeCases:
    def test_separator_is_alphanumeric(self):
        # "foo bar baz", separator="a" (should not be removed)
        assert slugify("foo bar baz", separator="a") == "fooaabaraabaz"

    def test_separator_is_ignored_char(self):
        # "foo bar baz", separator="x", ignore="x"
        assert slugify("foo bar baz", separator="x", ignore="x") == "fooxbarxbaz"

    def test_all_ignored_chars(self):
        # "!!!", ignore="!" => "!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_truncate_zero(self):
        # "foo bar", truncate=0 => None
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # "foo bar", truncate=-1 => no truncation, normal slug
        assert slugify("foo bar", truncate=-1) == "foo-bar"

    def test_ignore_is_empty_list(self):
        # "foo!bar", ignore=[] => "foobar"
        assert slugify("foo!bar", ignore=[]) == "foobar"

    def test_ignore_is_empty_string(self):
        # "foo!bar", ignore="" => "foobar"
        assert slugify("foo!bar", ignore="") == "foobar"

class TestSlugifyNoTranslitFile:
    @pytest.fixture(autouse=True)
    def remove_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove the file if it exists
        file_path = tmp_path / "slugify_data.json"
        if file_path.exists():
            file_path.unlink()
        monkeypatch.chdir(tmp_path)
        yield

    def test_ascii_without_translit_file(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_unicode_without_translit_file(self):
        # No transliteration, so unicode chars are removed
        assert slugify("你好，世界") is None

    def test_unicode_with_ignored_chars_without_translit_file(self):
        # Only ignored chars are preserved
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好"