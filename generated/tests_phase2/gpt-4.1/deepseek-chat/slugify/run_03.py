# test_slugify.py

import json
import os
import pytest
from pathlib import Path
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for all tests.
    """
    # Example transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "",         # ’ (apostrophe)
        "8216": "",         # ‘ (apostrophe)
        "8211": "-",        # – (en dash)
        "8212": "-",        # — (em dash)
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch cwd so implementation finds the file
    monkeypatch.chdir(tmp_path)
    yield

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

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_separator_with_special_char(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_is_space(self):
        assert slugify("foo bar", separator=" ") == "foo bar"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) => Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320,22909,65292,19990,30028)
        # 65292 is '，' (Chinese comma), not in translit_map, so removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"]
        # "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_single_ignored_character(self):
        # ignore "你"
        # "你好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_with_accented_char(self):
        # é (233) => e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü (252) => u
        assert slugify("für") == "fur"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me maybe" => "call-me-maybe" (13 chars)
        # truncate=13 should keep all
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        # "call me maybe" => "call-me-maybe"
        # truncate=10: "call-me"
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "foo bar" => "foo-bar"
        # truncate=2: no word fits
        assert slugify("foo bar", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "foo bar" => "foo-bar"
        # truncate=3: "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz" => "foo_bar_baz"
        # truncate=7: "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界" => "ni-hao-shi-jie"
        # truncate=6: "ni-hao"
        assert slugify("你好，世界", truncate=6) == "ni-hao"

    def test_truncate_with_separator_length(self):
        # "foo bar baz" => "foo-bar-baz"
        # truncate=8: "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_multiple_punctuation(self):
        # ignore comma and exclamation
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,bar!"

    def test_ignore_unicode_char(self):
        # ignore "你"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_separator_char(self):
        # ignore "-" (should not be removed)
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap(self):
        # ignore "_" and use "_" as separator
        assert slugify("foo_bar baz", ignore="_", separator="_") == "foo_bar_baz"

    def test_ignore_with_truncate(self):
        # "foo, bar, baz" with ignore="," and truncate=7
        # "foo,bar"
        assert slugify("foo, bar, baz", ignore=",", truncate=7) == "foo,bar"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # input is only ignored chars
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_spaces(self):
        # input is spaces and ignored chars
        assert slugify("  !!  ", ignore="!") == "!!"

    def test_all_ignored_and_punctuation(self):
        # input is "!!!???" with ignore="!?"
        assert slugify("!!!???", ignore=["!", "?"]) == "!!!???"

    def test_no_valid_slug_after_cleanup(self):
        # input is only punctuation, none ignored
        assert slugify("...,,,") is None

    def test_separator_is_ignored_char(self):
        # ignore "-" and use "-" as separator
        assert slugify("foo-bar baz", ignore="-", separator="-") == "foo-bar-baz"

    def test_separator_is_alphanumeric(self):
        # separator is "x"
        assert slugify("foo bar", separator="x") == "fooxbar"

    def test_separator_is_unicode(self):
        # separator is "—" (em dash, 8212)
        assert slugify("foo bar", separator="—") == "foo—bar"

class TestSlugifyFileNotFound:
    def test_missing_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove the file if present
        data_path = tmp_path / "slugify_data.json"
        if data_path.exists():
            data_path.unlink()
        monkeypatch.chdir(tmp_path)
        with pytest.raises(FileNotFoundError):
            slugify("foo")