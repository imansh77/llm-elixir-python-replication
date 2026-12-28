# test_slugify.py

import pytest
import json
import os
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, tmp_path):
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "25240": "de",    # 的
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch os.path.dirname(__file__) to tmp_path
    monkeypatch.setattr("os.path.dirname", lambda _: str(tmp_path))
    # Patch open to use the test file for slugify_data.json
    orig_open = builtins.open

    def open_patch(file, *args, **kwargs):
        if file.endswith("slugify_data.json"):
            return orig_open(str(data_path), *args, **kwargs)
        return orig_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", open_patch)
    # Force reload of transliteration map in implementation
    import importlib
    import implementation
    importlib.reload(implementation)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator="")

    def test_separator_non_string(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator=123)

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320,22909,65292,19990,30028)
        # 65292 is '，' (Chinese comma), not in translit map, so removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # Ignore "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_ignore(self):
        # Ignore only "你"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated(self):
        # Character not in translit map and not alnum is removed
        assert slugify("你好🙂") == "ni-hao"

    def test_unicode_with_combining_marks(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ö (246) -> o, ü (252) -> u
        assert slugify("Schrödinger über alles") == "schrodinger-uber-alles"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_one_word(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # No word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_truncate_non_int(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate="ten")

    def test_truncate_with_separator(self):
        # Separator length matters
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list(self):
        # Ignore comma and exclamation
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,-bar!"

    def test_ignore_non_string(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_word(self):
        # Ignore a whole word
        assert slugify("foo bar", ignore=["bar"]) == "foo-bar"

    def test_ignore_unicode(self):
        # Ignore "你" (20320)
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_and_truncate(self):
        # "你" is ignored, so not counted in truncation
        assert slugify("你好世界", ignore="你", truncate=6) == "你-hao-shi"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, so slug is just the ignored chars
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_and_truncate(self):
        # All ignored, but truncate too small
        assert slugify("!!!", ignore=["!"], truncate=2) == "!!"

    def test_all_ignored_and_truncate_none_left(self):
        # All ignored, but truncate too small for any
        assert slugify("!!!", ignore=["!"], truncate=0) is None

    def test_only_whitespace(self):
        assert slugify("    ") is None

    def test_only_ignored_whitespace(self):
        assert slugify("   ", ignore=" ") == "   "

    def test_separator_strip(self):
        # Should not have leading/trailing separator
        assert slugify(" foo ") == "foo"

    def test_separator_strip_with_truncate(self):
        # Should not have leading/trailing separator after truncation
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_multiple_separators(self):
        # Should not have repeated separators
        assert slugify("foo   bar   baz") == "foo-bar-baz"

    def test_ignore_separator_char(self):
        # If separator is in ignore, it should be preserved in words
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_separator_char_and_custom_separator(self):
        # Separator is '_', ignore is '-'
        assert slugify("foo-bar", separator="_", ignore="-") == "foo-bar"

class TestSlugifyIntegration:
    def test_mixed_language_and_options(self):
        # "你好, Café!" with ignore and custom separator
        assert slugify("你好, Café!", separator=".", ignore=[",", "!"], lowercase=False) == "Ni.Hao.Cafe"

    def test_long_unicode_sentence(self):
        # "你好，世界！这是一个测试。" (with some chars not in translit map)
        # Only 你, 好, 世, 界, 的 are in map
        s = "你好，世界！这是一个测试。"
        # 你: Ni, 好: Hao, 世: Shi, 界: Jie, 的: de
        # 这, 是, 一, 个, 测, 试 are not in map, so removed
        assert slugify(s) == "ni-hao-shi-jie"

    def test_ignore_word_and_unicode(self):
        # Ignore "shi"
        assert slugify("你好，世界", ignore="shi") == "ni-hao-shi-jie"

    def test_ignore_list_with_unicode(self):
        # Ignore ["你", "shi"]
        assert slugify("你好，世界", ignore=["你", "shi"]) == "你-hao-shi-jie"