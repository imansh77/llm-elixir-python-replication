# test_slugify.py

import os
import json
import pytest
import unicodedata
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
    """
    Automatically patch the transliteration map for all tests.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
        "233": "e",
        "252": "u",
        "246": "o",
        "252": "u",
        "20170": "Xian ",
        "12354": "a",
        "12356": "i",
        "12358": "u",
        "1040": "A",
        "1041": "B",
        "1042": "V",
        "1043": "G",
        "1044": "D",
        "1045": "E",
        "1046": "Zh",
        "1047": "Z",
        "1048": "I",
        "1049": "J",
        "10410": "K",
        "10411": "L",
        "10412": "M",
        "10413": "N",
        "10414": "O",
        "10415": "P",
        "10416": "R",
        "10417": "S",
        "10418": "T",
        "10419": "U",
        "10420": "F",
        "10421": "H",
        "10422": "C",
        "10423": "Ch",
        "10424": "Sh",
        "10425": "Shch",
        "10426": "",
        "10427": "Y",
        "10428": "",
        "10429": "E",
        "10430": "Yu",
        "10431": "Ya",
    }
    # Write to a temp file
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch os.path.dirname(__file__) to tmp_path
    monkeypatch.setattr(
        "implementation.os.path.dirname",
        lambda _: str(tmp_path)
    )
    # Patch open to only intercept the slugify_data.json file
    orig_open = builtins.open

    def open_patch(file, *args, **kwargs):
        if os.path.basename(file) == "slugify_data.json":
            return orig_open(data_file, *args, **kwargs)
        return orig_open(file, *args, **kwargs)

    monkeypatch.setattr("builtins.open", open_patch)
    # Force reload of transliteration map in implementation
    import importlib
    import implementation
    importlib.reload(implementation)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_just_enough(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_cuts_at_separator(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_removes_trailing_separator(self):
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_separator_non_string(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_latin_accented(self):
        assert slugify("Café") == "cafe"

    def test_unicode_umlaut(self):
        assert slugify("für") == "fur"

    def test_unicode_mixed(self):
        assert slugify("Café für") == "cafe-fur"

    def test_unicode_chinese(self):
        # 你 (20320): "Ni ", 好 (22909): "Hao "
        assert slugify("你好") == "ni-hao"

    def test_unicode_chinese_with_ignored(self):
        # 你, 好 ignored, 世界 transliterated
        # 世 (19990): "Shi ", 界 (30028): "Jie "
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_chinese_with_partial_ignore(self):
        # Ignore only "你"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_unicode_russian(self):
        # АБВГДЕ (1040-1045): "A", "B", "V", "G", "D", "E"
        assert slugify("АБВГДЕ") == "abvgde"

    def test_unicode_japanese(self):
        # あ (12354): "a", い (12356): "i", う (12358): "u"
        assert slugify("あいう") == "aiu"

    def test_unicode_unknown_char(self):
        # Char not in translit map, should be skipped
        assert slugify("𝄞") is None

    def test_unicode_mixed_ascii_and_unicode(self):
        assert slugify("foo 你好 bar") == "foo-ni-hao-bar"

    def test_unicode_with_combining_marks(self):
        # e + combining acute accent
        s = "Cafe\u0301"
        assert slugify(s) == "cafe"

class TestSlugifyIgnoreOption:
    def test_ignore_str(self):
        # Ignore "é", so it remains in output
        assert slugify("Café", ignore="é") == "café"

    def test_ignore_list(self):
        # Ignore "é" and "f"
        assert slugify("Café", ignore=["é", "f"]) == "caféf"

    def test_ignore_unicode(self):
        # Ignore "你"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_punctuation(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_space(self):
        # Ignore space, so spaces are preserved (but separator still used)
        assert slugify("foo bar", ignore=" ") == "foo-bar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_str(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All chars ignored, so output is input
        assert slugify("abc", ignore=["a", "b", "c"]) == "abc"

    def test_all_ignored_but_punctuation(self):
        # Only punctuation remains, should return None
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # Truncate fits only first word
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_ignored(self):
        # "你" is ignored, "好" transliterated, truncate fits only "你"
        assert slugify("你好", ignore=["你"], truncate=1) == "你"

    def test_truncate_with_separator(self):
        # "foo-bar" is 7, truncate=7, should include both
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_cuts_at_separator(self):
        # "foo-bar-baz" is 11, truncate=8, should be "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_removes_trailing_separator(self):
        # "foo-bar-" is 8, truncate=8, should be "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_with_no_valid_slug(self):
        # Only punctuation, should return None
        assert slugify("!!!", truncate=2) is None

class TestSlugifySeparator:
    def test_separator_dash(self):
        assert slugify("foo bar baz", separator="-") == "foo-bar-baz"

    def test_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_invalid_empty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_separator_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=123)

class TestSlugifyOutputType:
    def test_output_type_str(self):
        result = slugify("foo bar")
        assert isinstance(result, str)

    def test_output_type_none(self):
        assert slugify("!!!") is None

class TestSlugifyNormalization:
    def test_nfkd_normalization(self):
        # "é" (U+00E9) decomposes to "e" + combining acute
        s = unicodedata.normalize("NFC", "é")
        assert slugify(s) == "e"

    def test_nfkd_normalization_with_ignore(self):
        # "é" ignored, so remains as "é"
        s = unicodedata.normalize("NFC", "é")
        assert slugify(s, ignore="é") == "é"