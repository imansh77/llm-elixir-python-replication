# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map(monkeypatch, tmp_path):
    # Provide a minimal slugify_data.json for all tests
    translit_data = {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",
        "25243": "Shi",
        "30028": "Jie",
        "20170": "Xian",
        "12354": "a",
        "12426": "i",
        "12459": "ka",
        "12473": "su",
        "12461": "ki",
        "12463": "ku",
        "12471": "shi",
        "12435": "n",
        "12450": "a",
        "12452": "i",
        "12454": "u",
        "12456": "e",
        "12458": "o",
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the module's __file__ to point to tmp_path
    module = __import__("implementation")
    monkeypatch.setattr(module, "__file__", str(tmp_path / "implementation.py"))
    # Patch the transliteration map to reload from our file
    monkeypatch.setattr(module, "_TRANSLIT_MAP", translit_data)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase_preserved(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_ascii_separator_strip_repeats(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"

    def test_ascii_separator_strip_leading_trailing(self):
        assert slugify("  foo  ", separator="--") == "foo"

    def test_ascii_separator_empty_string(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator="")

    def test_ascii_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" (20320,22909,65292,19990,30028)
        # 65292 is '，' (comma), not in translit map, so removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_transliteration_with_ignore(self):
        # ignore ["你", "好"]
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_str(self):
        # ignore "你" (as str)
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_transliteration_with_mixed_ignore(self):
        # ignore ["你", "世"]
        assert slugify("你好，世界", ignore=["你", "世"]) == "你-hao-世-jie"

    def test_unicode_transliteration_with_non_ascii_separator(self):
        # separator is "_"
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_transliteration_with_punctuation_only(self):
        # "，" is not in translit map, so removed
        assert slugify("，") is None

    def test_unicode_transliteration_with_japanese(self):
        # "アイウエオ" (12450,12452,12454,12456,12458)
        # translit: a, i, u, e, o
        assert slugify("アイウエオ") == "a-i-u-e-o"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call me maybe" => "call-me-maybe" (13 chars)
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        # "call me maybe" => "call-me" (7 chars)
        assert slugify("call me maybe", truncate=7) == "call-me"

    def test_truncate_too_small(self):
        # "call me maybe" => truncate=2, no word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "call me maybe" => truncate=4, only "call" fits
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_with_separator(self):
        # "foo bar baz" => truncate=7, "foo-bar" (7 chars)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_unicode(self):
        # "你好 世界" => "ni-hao-shi-jie" (13 chars)
        assert slugify("你好 世界", truncate=5) == "ni-hao"

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo bar", truncate="5")

class TestSlugifyIgnore:
    def test_ignore_ascii(self):
        # ignore "o"
        assert slugify("foo bar", ignore="o") == "foo-bar"

    def test_ignore_ascii_list(self):
        # ignore ["o", "b"]
        assert slugify("foo bar", ignore=["o", "b"]) == "foo-bar"

    def test_ignore_punctuation(self):
        # ignore ","
        assert slugify("foo, bar", ignore=",") == "foo,-bar"

    def test_ignore_unicode(self):
        # ignore "你"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo bar", ignore=123)

    def test_ignore_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_str(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # input is "!!!", ignore "!"
        assert slugify("!!!", ignore="!") is None

    def test_all_ignored_characters_and_spaces(self):
        # input is "!!!   !!!", ignore "!"
        assert slugify("!!!   !!!", ignore="!") is None

    def test_separator_in_ignore(self):
        # separator is "-", ignore "-"
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_and_ignore_overlap(self):
        # separator is "_", ignore "_"
        assert slugify("foo_bar", separator="_", ignore="_") == "foo_bar"

    def test_separator_is_alphanumeric(self):
        # separator is "a"
        assert slugify("foo bar", separator="a") == "foaabar"

    def test_separator_is_space(self):
        # separator is " "
        assert slugify("foo   bar", separator=" ") == "foo bar"

    def test_separator_multiple_chars_and_ignore(self):
        # separator is "--", ignore "-"
        assert slugify("foo-bar", separator="--", ignore="-") == "foo--bar"

    def test_slug_is_empty_after_cleanup(self):
        # input is "!!!", nothing to keep
        assert slugify("!!!") is None

    def test_slug_is_empty_after_truncate(self):
        # input is "foo bar", truncate=1
        assert slugify("foo bar", truncate=1) is None

    def test_slug_with_unicode_and_ascii(self):
        # "你好, foo!" => "ni-hao-foo"
        assert slugify("你好, foo!") == "ni-hao-foo"

    def test_slug_with_unicode_and_ignored_ascii(self):
        # "你好, foo!" ignore "f"
        assert slugify("你好, foo!", ignore="f") == "ni-hao-foo"

    def test_slug_with_unicode_and_ignored_unicode(self):
        # "你好, foo!" ignore "你"
        assert slugify("你好, foo!", ignore="你") == "你-hao-foo"