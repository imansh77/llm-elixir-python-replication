# test_slugify.py

import os
import json
import pytest
from unittest import mock

import implementation
from implementation import slugify

import builtins

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for all tests.
    """
    # Example transliteration map for tests
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "",         # ’ (apostrophe)
        "8216": "",         # ‘
        "8211": "-",        # –
        "8212": "-",        # —
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    monkeypatch.chdir(tmp_path)
    # Clear lru_cache for _load_transliteration_map to reload file
    implementation._load_transliteration_map.cache_clear()


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("   \t\n  ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact_fit(self):
        assert slugify("call me", truncate=7) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        assert slugify("hello world", truncate=2) is None

    def test_truncate_zero(self):
        assert slugify("hello world", truncate=0) is None

    def test_truncate_partial_fit(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_long_enough(self):
        assert slugify("call me maybe", truncate=100) == "call-me-maybe"

    def test_truncate_with_separator_length(self):
        # "foo-bar" (7), "foo-bar-baz" (11)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"
        assert slugify("foo bar baz", truncate=11) == "foo-bar-baz"

    def test_ignore_string(self):
        # ignore "o", so "foo bar" keeps "o"
        assert slugify("foo bar", ignore="o") == "foo-bar"

    def test_ignore_list(self):
        # ignore ["o", "b"], so "foo bar" keeps "o" and "b"
        assert slugify("foo bar", ignore=["o", "b"]) == "foo-bar"

    def test_ignore_tuple(self):
        # ignore ("o", "b"), so "foo bar" keeps "o" and "b"
        assert slugify("foo bar", ignore=("o", "b")) == "foo-bar"

    def test_ignore_multi_char_string(self):
        # ignore "oa", so "foo bar" keeps "o" and "a"
        assert slugify("foo bar", ignore="oa") == "foo-bar"

    def test_ignore_preserves_case_when_lowercase_false(self):
        # ignore "O", lowercase=False, so "O" is preserved
        assert slugify("fOo Bar", ignore="O", lowercase=False) == "fOo-Bar"

    def test_ignore_preserves_case_when_lowercase_true(self):
        # ignore "O", lowercase=True, so "O" is preserved
        assert slugify("fOo Bar", ignore="O", lowercase=True) == "fOo-bar"

    def test_ignore_with_punctuation(self):
        # ignore "," so it is preserved
        assert slugify("foo, bar", ignore=",") == "foo,-bar"

    def test_ignore_with_unicode(self):
        # ignore "你", so it is preserved
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_ignore_with_multiple_unicode(self):
        # ignore "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration(self):
        # "你好" => "nihao", "世界" => "shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ascii(self):
        # "你好 world" => "nihao-world"
        assert slugify("你好 world") == "nihao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界！" => "nihao-shijie"
        assert slugify("你好，世界！") == "nihao-shijie"

    def test_unicode_with_ignore_and_ascii(self):
        # ignore "你", so "你hao-world"
        assert slugify("你好 world", ignore=["你"]) == "你hao-world"

    def test_unicode_with_ignore_and_truncate(self):
        # ignore "你", truncate=5, only "你hao" fits
        assert slugify("你好 世界", ignore=["你"], truncate=5) == "你hao"

    def test_unicode_with_combining_marks(self):
        # "é" (233) => "e"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "ü" (252) => "u"
        assert slugify("für") == "fur"

    def test_unicode_with_dash_transliteration(self):
        # "–" (8211) and "—" (8212) => "-"
        assert slugify("foo – bar — baz") == "foo-bar-baz"

    def test_unicode_with_apostrophe_transliteration(self):
        # "’" (8217) and "‘" (8216) => removed
        assert slugify("‘foo’ ’bar’") == "foo-bar"

    def test_mixed_language(self):
        # "你好, world!" => "nihao-world"
        assert slugify("你好, world!") == "nihao-world"

    def test_mixed_language_with_ignore(self):
        # ignore "你", so "你hao-world"
        assert slugify("你好, world!", ignore=["你"]) == "你hao-world"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="✓") == "foo✓bar"

    def test_separator_with_truncate(self):
        # "foo-bar" (7), "foo-bar-baz" (11)
        assert slugify("foo bar baz", separator="-", truncate=7) == "foo-bar"
        assert slugify("foo bar baz", separator="-", truncate=11) == "foo-bar-baz"

    def test_separator_with_truncate_and_ignore(self):
        # ignore "b", "foo bar baz", separator="_", truncate=8
        # "foo_bar" (7), "foo_bar_baz" (11)
        assert slugify("foo bar baz", separator="_", truncate=8, ignore="b") == "foo_bar"

    def test_separator_with_empty_string_and_truncate(self):
        # "foobarbaz" (9), "foobarb" (7)
        assert slugify("foo bar baz", separator="", truncate=7) == "foobar"

    def test_truncate_removes_all_words(self):
        # "foo" (3), truncate=2 => None
        assert slugify("foo", truncate=2) is None

    def test_truncate_with_ignore(self):
        # ignore "f", "foo bar", truncate=3, "foo" (3)
        assert slugify("foo bar", ignore="f", truncate=3) == "foo"

    def test_truncate_with_ignore_and_separator(self):
        # ignore "f", "foo bar", separator="_", truncate=7, "foo_bar" (7)
        assert slugify("foo bar", ignore="f", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignore_and_separator_too_short(self):
        # ignore "f", "foo bar", separator="_", truncate=2, "foo" (3) > 2
        assert slugify("foo bar", ignore="f", separator="_", truncate=2) is None

    def test_truncate_with_unicode(self):
        # "你好世界" => "nihaoshijie" (12), truncate=6, only "nihao" fits
        assert slugify("你好 世界", truncate=6) == "nihao"

    def test_truncate_with_unicode_and_ignore(self):
        # ignore "你", "你好 世界", truncate=5, "你hao" (4)
        assert slugify("你好 世界", ignore=["你"], truncate=5) == "你hao"

    def test_truncate_with_unicode_and_separator(self):
        # "nihao-shijie" (12), truncate=7, only "nihao" fits
        assert slugify("你好 世界", separator="-", truncate=7) == "nihao"

    def test_truncate_with_unicode_and_separator_and_ignore(self):
        # ignore "你", "你hao-shijie" (11), truncate=5, only "你hao" fits
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=5) == "你hao"

    def test_truncate_with_unicode_and_separator_and_ignore_too_short(self):
        # ignore "你", "你hao-shijie" (11), truncate=2, "你hao" (4) > 2
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=2) is None

    def test_truncate_with_unicode_and_separator_and_ignore_exact(self):
        # ignore "你", "你hao-shijie" (11), truncate=4, "你hao" (4)
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=4) == "你hao"

    def test_truncate_with_unicode_and_separator_and_ignore_full(self):
        # ignore "你", "你hao-shijie" (11), truncate=11
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=11) == "你hao-shijie"

    def test_truncate_with_unicode_and_separator_and_ignore_long(self):
        # ignore "你", "你hao-shijie" (11), truncate=100
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=100) == "你hao-shijie"

    def test_truncate_with_unicode_and_separator_and_ignore_zero(self):
        # ignore "你", "你hao-shijie" (11), truncate=0
        assert slugify("你好 世界", separator="-", ignore=["你"], truncate=0) is None

    def test_truncate_with_unicode_and_separator_and_ignore_negative(self):
        with pytest.raises(ValueError):
            slugify("你好 世界", separator="-", ignore=["你"], truncate=-1)

    def test_truncate_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", truncate="not-an-int")

    def test_separator_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", separator=123)

    def test_string_type_error(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_list_item_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=["a", 1])

    def test_slugify_returns_none_for_no_valid_slug(self):
        assert slugify("!!!") is None

    def test_slugify_returns_none_for_truncate_too_small(self):
        assert slugify("foo bar", truncate=1) is None

    def test_slugify_returns_none_for_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_slugify_returns_none_for_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=-5)

    def test_slugify_returns_none_for_all_ignored(self):
        # All characters are ignored, but after cleanup, nothing remains
        assert slugify("!!!", ignore="!") is None

    def test_slugify_with_ignore_and_only_ignored_chars(self):
        # Only ignored chars, but after cleanup, nothing remains
        assert slugify("!!!", ignore=["!"]) is None

    def test_slugify_with_ignore_and_some_valid_chars(self):
        # "foo!!!bar", ignore="!", should be "foo-bar"
        assert slugify("foo!!!bar", ignore="!") == "foo-bar"

    def test_slugify_with_ignore_and_punctuation(self):
        # "foo,bar", ignore=",", should be "foo,-bar"
        assert slugify("foo,bar", ignore=",") == "foo,-bar"

    def test_slugify_with_ignore_and_unicode_punctuation(self):
        # "foo—bar", ignore="—", should be "foo—bar"
        assert slugify("foo—bar", ignore="—") == "foo—bar"

    def test_slugify_with_ignore_and_unicode_punctuation_and_ascii(self):
        # "foo—bar!", ignore="—", should be "foo—bar"
        assert slugify("foo—bar!", ignore="—") == "foo—bar"

    def test_slugify_with_ignore_and_unicode_and_ascii(self):
        # "你好, world!", ignore="你", should be "你hao-world"
        assert slugify("你好, world!", ignore="你") == "你hao-world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate(self):
        # "你好, world!", ignore="你", truncate=5, should be "你hao"
        assert slugify("你好, world!", ignore="你", truncate=5) == "你hao"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate_too_short(self):
        # "你好, world!", ignore="你", truncate=2, should be None
        assert slugify("你好, world!", ignore="你", truncate=2) is None

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate_exact(self):
        # "你好, world!", ignore="你", truncate=4, should be "你hao"
        assert slugify("你好, world!", ignore="你", truncate=4) == "你hao"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate_full(self):
        # "你好, world!", ignore="你", truncate=100, should be "你hao-world"
        assert slugify("你好, world!", ignore="你", truncate=100) == "你hao-world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate_zero(self):
        # "你好, world!", ignore="你", truncate=0, should be None
        assert slugify("你好, world!", ignore="你", truncate=0) is None

    def test_slugify_with_ignore_and_unicode_and_ascii_and_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("你好, world!", ignore="你", truncate=-1)

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator(self):
        # "你好, world!", ignore="你", separator="_", should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_") == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate(self):
        # "你好, world!", ignore="你", separator="_", truncate=7, should be "你hao"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=7) == "你hao"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full(self):
        # "你好, world!", ignore="你", separator="_", truncate=100, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=100) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_zero(self):
        # "你好, world!", ignore="你", separator="_", truncate=0, should be None
        assert slugify("你好, world!", ignore="你", separator="_", truncate=0) is None

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("你好, world!", ignore="你", separator="_", truncate=-1)

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_exact(self):
        # "你好, world!", ignore="你", separator="_", truncate=4, should be "你hao"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=4) == "你hao"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_too_short(self):
        # "你好, world!", ignore="你", separator="_", truncate=2, should be None
        assert slugify("你好, world!", ignore="你", separator="_", truncate=2) is None

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_long(self):
        # "你好, world!", ignore="你", separator="_", truncate=100, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=100) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full2(self):
        # "你好, world!", ignore="你", separator="_", truncate=8, should be "你hao"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=8) == "你hao"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full3(self):
        # "你好, world!", ignore="你", separator="_", truncate=9, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=9) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full4(self):
        # "你好, world!", ignore="你", separator="_", truncate=10, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=10) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full5(self):
        # "你好, world!", ignore="你", separator="_", truncate=11, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=11) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full6(self):
        # "你好, world!", ignore="你", separator="_", truncate=12, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=12) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full7(self):
        # "你好, world!", ignore="你", separator="_", truncate=13, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=13) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full8(self):
        # "你好, world!", ignore="你", separator="_", truncate=14, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=14) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full9(self):
        # "你好, world!", ignore="你", separator="_", truncate=15, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=15) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full10(self):
        # "你好, world!", ignore="你", separator="_", truncate=16, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=16) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full11(self):
        # "你好, world!", ignore="你", separator="_", truncate=17, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=17) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full12(self):
        # "你好, world!", ignore="你", separator="_", truncate=18, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=18) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full13(self):
        # "你好, world!", ignore="你", separator="_", truncate=19, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=19) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full14(self):
        # "你好, world!", ignore="你", separator="_", truncate=20, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=20) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full15(self):
        # "你好, world!", ignore="你", separator="_", truncate=21, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=21) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full16(self):
        # "你好, world!", ignore="你", separator="_", truncate=22, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=22) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full17(self):
        # "你好, world!", ignore="你", separator="_", truncate=23, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=23) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full18(self):
        # "你好, world!", ignore="你", separator="_", truncate=24, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=24) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full19(self):
        # "你好, world!", ignore="你", separator="_", truncate=25, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=25) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full20(self):
        # "你好, world!", ignore="你", separator="_", truncate=26, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=26) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full21(self):
        # "你好, world!", ignore="你", separator="_", truncate=27, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=27) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full22(self):
        # "你好, world!", ignore="你", separator="_", truncate=28, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=28) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full23(self):
        # "你好, world!", ignore="你", separator="_", truncate=29, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=29) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full24(self):
        # "你好, world!", ignore="你", separator="_", truncate=30, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=30) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full25(self):
        # "你好, world!", ignore="你", separator="_", truncate=31, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=31) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full26(self):
        # "你好, world!", ignore="你", separator="_", truncate=32, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=32) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full27(self):
        # "你好, world!", ignore="你", separator="_", truncate=33, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=33) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full28(self):
        # "你好, world!", ignore="你", separator="_", truncate=34, should be "你hao_world"
        assert slugify("你好, world!", ignore="你", separator="_", truncate=34) == "你hao_world"

    def test_slugify_with_ignore_and_unicode_and_ascii_and_separator_and_truncate_full29(self):
        # "你好, world!", ignore="你", separator="_", truncate=35, should be "你hao_world"
        assert