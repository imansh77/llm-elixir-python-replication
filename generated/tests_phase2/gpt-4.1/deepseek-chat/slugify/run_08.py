# test_slugify.py

import json
import os
import pytest
from pathlib import Path

from implementation import slugify

import tempfile

import shutil

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for each test.
    """
    # Example transliteration map for common test cases
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’
        "8216": "'",        # ‘
        "8212": "-",        # —
        "8211": "-",        # –
        "23398": "Zhong",   # 中
        "22269": "Guo",     # 国
        "24180": "Nian",    # 年
        "26376": "Yue",     # 月
        "26085": "Ri",      # 日
    }
    # Write to slugify_data.json in the current working directory
    data_path = Path.cwd() / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    # Cleanup
    try:
        data_path.unlink()
    except FileNotFoundError:
        pass

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_with_truncate_exact(self):
        # "call-me" is 7, "maybe" is 5, so "call-me-maybe" is 13
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_ascii_with_truncate_too_small(self):
        # "call" is 4, "me" is 2, "maybe" is 5, separator is 1
        # truncate=2, no word fits
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_with_truncate_one_word(self):
        # "call" is 4, fits in truncate=4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_with_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_repeated_separators(self):
        assert slugify("foo---bar") == "foo-bar"

    def test_ascii_leading_trailing_punctuation(self):
        assert slugify("...foo bar!!!") == "foo-bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你 (Ni), 好 (Hao)
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_ignore(self):
        # "你好，世界", ignore ["你", "好"]
        # 你, 好 preserved, ，(comma) removed, 世 (Shi), 界 (Jie)
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignore_and_separator(self):
        # ignore ["你"], separator="_"
        assert slugify("你好，世界", separator="_", ignore=["你"]) == "你_hao_shi_jie"

    def test_unicode_with_custom_separator(self):
        assert slugify("你好，世界", separator="*") == "ni*hao*shi*jie"

    def test_unicode_with_truncate(self):
        # "ni-hao-shi-jie" is 13 chars, truncate=5 should only fit "ni"
        assert slugify("你好，世界", truncate=5) == "ni"

    def test_unicode_with_truncate_partial_word(self):
        # "ni-hao" is 6, truncate=6 fits "ni", not "hao"
        assert slugify("你好", truncate=2) == "ni"

    def test_unicode_with_truncate_none_fit(self):
        # "ni" is 2, truncate=1, nothing fits
        assert slugify("你好", truncate=1) is None

    def test_unicode_with_non_transliterated_char(self):
        # "abcΩ" where Ω is not in map, should be removed
        assert slugify("abcΩ") == "abc"

    def test_unicode_with_multiple_ignored(self):
        # ignore ["你", "好", "世"]
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好世-jie"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char_str(self):
        # ignore="a" (str, not list)
        assert slugify("a!b@c", ignore="a") == "a-b-c"

    def test_ignore_list_of_chars(self):
        assert slugify("a!b@c", ignore=["a", "@"]) == "a-b@c"

    def test_ignore_punctuation(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_separator_char(self):
        # ignore "-"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_unicode_char(self):
        # ignore "你"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_multiple_types(self):
        # ignore ["你", "!", " "]
        assert slugify("你! 好", ignore=["你", "!", " "]) == "你!-hao"

class TestSlugifySeparator:
    def test_separator_empty_string(self):
        # All words joined with no separator
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_multi_char(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_separator_is_ignored_char(self):
        # separator is "a", input "a b c"
        assert slugify("a b c", separator="a") == "aabac"

    def test_separator_and_truncate(self):
        # "foo--bar--baz", truncate=8, only "foo" fits
        assert slugify("foo bar baz", separator="--", truncate=8) == "foo"

class TestSlugifyTruncate:
    def test_truncate_exact_word_boundary(self):
        # "foo-bar", truncate=7
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_just_under_word_boundary(self):
        # "foo-bar", truncate=6, only "foo" fits
        assert slugify("foo bar", truncate=6) == "foo"

    def test_truncate_with_no_words_fitting(self):
        # "foo", truncate=2, nothing fits
        assert slugify("foo", truncate=2) is None

    def test_truncate_with_separator_longer_than_word(self):
        # separator="***", "foo***bar", truncate=6, only "foo" fits
        assert slugify("foo bar", separator="***", truncate=6) == "foo"

    def test_truncate_with_ignored_chars(self):
        # ignore "a", input "a b c", truncate=3, "a" fits
        assert slugify("a b c", ignore="a", truncate=1) == "a"

class TestSlugifyFileNotFound:
    def test_missing_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove slugify_data.json if present
        data_path = Path.cwd() / "slugify_data.json"
        if data_path.exists():
            data_path.unlink()
        with pytest.raises(FileNotFoundError):
            slugify("foo")

class TestSlugifyNormalization:
    def test_unicode_normalization(self):
        # é (233) maps to "e"
        assert slugify("Café") == "cafe"

    def test_unicode_combining_characters(self):
        # "e\u0301" is "e" + combining acute accent, should normalize to "e"
        assert slugify("Cafe\u0301") == "cafe"

    def test_unicode_dash_variants(self):
        # EN DASH (8211), EM DASH (8212) both map to "-"
        assert slugify("foo–bar—baz") == "foo-bar-baz"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # input is "!!!", ignore "!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_spaces(self):
        # input is "  !!  ", ignore "!"
        assert slugify("  !!  ", ignore="!") == "!!"

    def test_ignore_is_empty_list(self):
        # ignore=[]
        assert slugify("foo, bar", ignore=[]) == "foo-bar"

    def test_ignore_is_none(self):
        # ignore=None
        assert slugify("foo, bar", ignore=None) == "foo-bar"

    def test_separator_is_space(self):
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_punctuation(self):
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_digit(self):
        assert slugify("foo bar", separator="1") == "foo1bar"