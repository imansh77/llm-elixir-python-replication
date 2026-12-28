# test_slugify.py

import json
import os
import pytest
from pathlib import Path
from unittest import mock

import implementation
from implementation import slugify

import tempfile

import builtins

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json():
    """
    Creates a temporary slugify_data.json file in the working directory
    with a representative transliteration map for tests.
    """
    data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’ (right single quotation mark)
        "8216": "'",        # ‘ (left single quotation mark)
        "8211": "-",        # – (en dash)
        "8212": "-",        # — (em dash)
        "231": "c",         # ç
        "246": "o",         # ö
        "252": "u",         # ü
        "241": "n",         # ñ
        "225": "a",         # á
        "233": "e",         # é
        "237": "i",         # í
        "243": "o",         # ó
        "250": "u",         # ú
        "191": "",          # ¿
        "161": "",          # ¡
    }
    path = Path("slugify_data.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    yield
    path.unlink(missing_ok=True)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_exact(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "call-me" is 7, "call-me-maybe" is 13, so truncate=2 should return None
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_to_separator(self):
        # "foo-bar-baz" truncated to 7 is "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_removes_trailing_separator(self):
        # "foo-bar-baz" truncated to 8 is "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_removes_trailing_separator_with_custom_separator(self):
        # "foo_bar_baz" truncated to 8 is "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=8) == "foo_bar"

    def test_truncate_zero(self):
        assert slugify("foo", truncate=0) is None

    def test_truncate_one(self):
        # "foo" truncated to 1 is "f"
        assert slugify("foo", truncate=1) == "f"

    def test_truncate_removes_all(self):
        # "foo bar" truncated to 1 is "f"
        assert slugify("foo bar", truncate=1) == "f"

    def test_truncate_removes_all_with_separator(self):
        # "foo bar" truncated to 2 is "fo"
        assert slugify("foo bar", truncate=2) == "fo"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_single_string(self):
        # "你好，世界", ignore="你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "你好x" => "ni-hao-x"
        assert slugify("你好x") == "ni-hao-x"

    def test_unicode_with_non_transliterated_and_ignored(self):
        # "你好x", ignore="x" => "ni-hao-x"
        assert slugify("你好x", ignore="x") == "ni-hao-x"

    def test_unicode_with_accented_characters(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accented(self):
        # "façade naïve coöperate" => "facade-naive-cooperate"
        assert slugify("façade naïve coöperate") == "facade-naive-cooperate"

    def test_unicode_with_spanish(self):
        # "¿Dónde está la piñata?" => "donde-esta-la-pinata"
        assert slugify("¿Dónde está la piñata?") == "donde-esta-la-pinata"

    def test_unicode_with_german_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_mixed_ignored_and_transliteration(self):
        # "你好, Café!", ignore=["你", "é"] => "你-hao-cafe"
        assert slugify("你好, Café!", ignore=["你", "é"]) == "你-hao-cafe"

class TestSlugifyIgnoreOption:
    def test_ignore_punctuation(self):
        # "foo-bar", ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_multiple_punctuation(self):
        # "foo--bar", ignore="-" => "foo--bar"
        assert slugify("foo--bar", ignore="-") == "foo--bar"

    def test_ignore_separator_and_punctuation(self):
        # "foo_bar", separator="_", ignore="_" => "foo_bar"
        assert slugify("foo_bar", separator="_", ignore="_") == "foo_bar"

    def test_ignore_separator_and_punctuation_with_truncate(self):
        # "foo_bar_baz", separator="_", ignore="_", truncate=7 => "foo_bar"
        assert slugify("foo_bar_baz", separator="_", ignore="_", truncate=7) == "foo_bar"

    def test_ignore_list(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_and_lowercase_false(self):
        # "FOO!BAR", ignore="!", lowercase=False => "FOO!BAR"
        assert slugify("FOO!BAR", ignore="!", lowercase=False) == "FOO!BAR"

    def test_ignore_unicode_char(self):
        # "你好", ignore="你" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_unicode_char_list(self):
        # "你好", ignore=["你"] => "你-hao"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_separator_is_not_removed(self):
        # "foo-bar", ignore="-", separator="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="-") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # "!!!", ignore="!" => "!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # "!!!", ignore="!", truncate=2 => "!!"
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_all_ignored_and_lowercase_false(self):
        # "!!!", ignore="!", lowercase=False => "!!!"
        assert slugify("!!!", ignore="!", lowercase=False) == "!!!"

    def test_separator_is_ignored(self):
        # "foo-bar", separator="-", ignore="-" => "foo-bar"
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_is_removed_if_not_ignored(self):
        # "foo-bar", separator="_" => "foo_bar"
        assert slugify("foo-bar", separator="_") == "foo_bar"

    def test_separator_is_removed_if_not_ignored_and_truncate(self):
        # "foo-bar-baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo-bar-baz", separator="_", truncate=7) == "foo_bar"

    def test_separator_is_removed_if_not_ignored_and_truncate_to_separator(self):
        # "foo-bar-baz", separator="_", truncate=8 => "foo_bar"
        assert slugify("foo-bar-baz", separator="_", truncate=8) == "foo_bar"

    def test_separator_is_removed_if_not_ignored_and_truncate_to_word(self):
        # "foo-bar-baz", separator="_", truncate=3 => "foo"
        assert slugify("foo-bar-baz", separator="_", truncate=3) == "foo"

    def test_separator_is_removed_if_not_ignored_and_truncate_to_zero(self):
        # "foo-bar-baz", separator="_", truncate=0 => None
        assert slugify("foo-bar-baz", separator="_", truncate=0) is None

class TestSlugifyFileNotFound:
    def test_missing_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove slugify_data.json and check for FileNotFoundError
        data_path = Path("slugify_data.json")
        if data_path.exists():
            data_path.unlink()
        with pytest.raises(FileNotFoundError):
            slugify("foo")

class TestSlugifyNormalization:
    def test_nfkc_normalization(self):
        # "ｅ́" (fullwidth e + combining acute) should normalize and transliterate to "e"
        s = "\uff45\u0301"  # fullwidth e + combining acute
        assert slugify(s) == "e"

    def test_nfkc_normalization_with_ignored(self):
        # "ｅ́" (fullwidth e + combining acute), ignore="ｅ" (fullwidth e)
        s = "\uff45\u0301"
        assert slugify(s, ignore="\uff45") == "\uff45"

class TestSlugifySeparator:
    def test_separator_multiple_chars(self):
        # "foo bar baz", separator="--" => "foo--bar--baz"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        # "foo bar", separator="✓" => "foo✓bar"
        assert slugify("foo bar", separator="✓") == "foo✓bar"

    def test_separator_is_removed_if_not_ignored(self):
        # "foo-bar", separator="_" => "foo_bar"
        assert slugify("foo-bar", separator="_") == "foo_bar"

    def test_separator_is_kept_if_ignored(self):
        # "foo-bar", separator="_", ignore="-" => "foo-bar"
        assert slugify("foo-bar", separator="_", ignore="-") == "foo-bar"