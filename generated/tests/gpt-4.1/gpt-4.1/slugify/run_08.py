# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
    """
    Automatically patch the transliteration map for all tests.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "8217": "",         # ’ (apostrophe)
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the module's _TRANSLIT_MAP to use this file
    import implementation

    def _load_transliteration_map():
        with open(data_file, encoding="utf-8") as f:
            return json.load(f)
    monkeypatch.setattr(implementation, "_load_transliteration_map", _load_transliteration_map)
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", _load_transliteration_map())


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
        assert slugify("foo bar baz", truncate=11) == "foo-bar-baz"

    def test_ascii_truncate_too_small(self):
        assert slugify("foo bar", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        assert slugify("foo bar", truncate=3) == "foo"

    def test_ascii_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_ascii_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_multiple_separators(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"

    def test_ascii_separator_strip(self):
        assert slugify("  foo  ", separator="--") == "foo"

    def test_ascii_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_ascii_separator_nonstring(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=1)

    def test_ascii_nonstring_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ascii_ignore_str(self):
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ascii_ignore_list(self):
        assert slugify("foo!bar?", ignore=["!", "?"]) == "foo!bar?"

    def test_ascii_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ascii_ignore_preserves(self):
        assert slugify("foo! bar?", ignore=["!", "?"]) == "foo!bar?"

    def test_ascii_ignore_and_separator(self):
        assert slugify("foo! bar!", ignore="!", separator="_") == "foo!_bar!"

    def test_ascii_ignore_and_truncate(self):
        assert slugify("foo! bar!", ignore="!", truncate=7) == "foo!"

    def test_ascii_ignore_and_truncate_none(self):
        assert slugify("foo! bar!", ignore="!", truncate=2) is None

    def test_ascii_ignore_and_lowercase_false(self):
        assert slugify("FOO! BAR!", ignore="!", lowercase=False) == "FOO!BAR!"

    def test_ascii_ignore_and_lowercase_true(self):
        assert slugify("FOO! BAR!", ignore="!", lowercase=True) == "foo!bar!"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_separator(self):
        assert slugify("你好", separator="_") == "ni_hao"

    def test_unicode_transliteration_with_ignore(self):
        # ignore ["你", "好"] => "你好"
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_unicode_mixed_ascii(self):
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_mixed_ascii_ignore(self):
        assert slugify("你好, world!", ignore=["你"]) == "你-hao-world"

    def test_unicode_with_punctuation(self):
        # 你好，世界 (comma is U+FF0C, 65292)
        # 你(20320): Ni, 好(22909): Hao, 世(19990): Shi, 界(30028): Jie
        s = "你好，世界"
        assert slugify(s) == "ni-hao-shi-jie"

    def test_unicode_with_ignore_and_transliteration(self):
        # ignore ["你", "好"] => "你好-shi-jie"
        s = "你好，世界"
        assert slugify(s, ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_combining_marks(self):
        # é (233) -> e, ü (252) -> u, ö (246) -> o
        s = "Café für Löwe"
        assert slugify(s) == "cafe-fur-lowe"

    def test_unicode_with_combining_marks_and_ignore(self):
        # ignore "é" (233)
        s = "Café"
        assert slugify(s, ignore="é") == "café"

    def test_unicode_with_non_transliterated(self):
        # Character not in translit map and not alnum or ignored: removed
        s = "你好★"
        assert slugify(s) == "ni-hao"

    def test_unicode_only_punctuation(self):
        s = "★☆"
        assert slugify(s) is None

    def test_unicode_only_ignored(self):
        s = "你你"
        assert slugify(s, ignore=["你"]) == "你你"

    def test_unicode_truncate(self):
        s = "你好，世界"
        # "ni-hao-shi-jie" (14 chars), truncate=8 => "ni-hao"
        assert slugify(s, truncate=8) == "ni-hao"

    def test_unicode_truncate_too_small(self):
        s = "你好，世界"
        # "ni-hao-shi-jie" (14 chars), truncate=2 => None
        assert slugify(s, truncate=2) is None

    def test_unicode_truncate_exact(self):
        s = "你好，世界"
        # "ni-hao-shi-jie" (14 chars), truncate=14 => "ni-hao-shi-jie"
        assert slugify(s, truncate=14) == "ni-hao-shi-jie"

    def test_unicode_truncate_one_word(self):
        s = "你好，世界"
        # "ni-hao-shi-jie", truncate=2 => None, truncate=3 => "ni"
        assert slugify(s, truncate=3) == "ni"

    def test_unicode_lowercase_false(self):
        s = "你好"
        assert slugify(s, lowercase=False) == "Ni-Hao"

    def test_unicode_separator_strip(self):
        s = "  你好  "
        assert slugify(s) == "ni-hao"

    def test_unicode_separator_multiple(self):
        s = "你好   世界"
        assert slugify(s) == "ni-hao-shi-jie"

    def test_unicode_separator_custom(self):
        s = "你好 世界"
        assert slugify(s, separator="__") == "ni__hao__shi__jie"


class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_only_ignored(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_truncate(self):
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_only_ignored_and_truncate_none(self):
        assert slugify("!!!", ignore="!", truncate=0) is None

    def test_separator_strip_leading_trailing(self):
        assert slugify("  foo  bar  ", separator="--") == "foo--bar"

    def test_separator_strip_repeated(self):
        assert slugify("foo   bar   baz", separator="--") == "foo--bar--baz"

    def test_separator_strip_all(self):
        assert slugify("   ", separator="--") is None

    def test_ignore_and_separator(self):
        assert slugify("foo! bar!", ignore="!", separator="_") == "foo!_bar!"

    def test_ignore_and_separator_strip(self):
        assert slugify("  foo!  bar!  ", ignore="!", separator="_") == "foo!_bar!"

    def test_ignore_and_separator_repeated(self):
        assert slugify("foo!   bar!", ignore="!", separator="_") == "foo!_bar!"

    def test_ignore_and_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("foo!", ignore="!", separator="")

    def test_ignore_and_separator_nonstring(self):
        with pytest.raises(ValueError):
            slugify("foo!", ignore="!", separator=1)

    def test_ignore_and_nonstring(self):
        with pytest.raises(TypeError):
            slugify("foo!", ignore=123)

    def test_truncate_and_separator(self):
        assert slugify("foo bar baz", truncate=7, separator="_") == "foo_bar"

    def test_truncate_and_separator_too_small(self):
        assert slugify("foo bar baz", truncate=2, separator="_") is None

    def test_truncate_and_separator_exact(self):
        assert slugify("foo bar baz", truncate=11, separator="_") == "foo_bar_baz"

    def test_truncate_and_separator_one_word(self):
        assert slugify("foo bar baz", truncate=3, separator="_") == "foo"

    def test_truncate_and_separator_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0, separator="_")

    def test_truncate_and_separator_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1, separator="_")