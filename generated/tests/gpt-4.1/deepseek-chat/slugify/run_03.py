# test_slugify.py

import json
import os
import pytest
from unittest import mock
from pathlib import Path

import implementation
from implementation import slugify

import tempfile

import builtins

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json():
    """
    Creates a temporary slugify_data.json file in the working directory
    with representative transliteration mappings for tests.
    """
    data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "8217": "",         # ’ (apostrophe)
        "8216": "",         # ‘
        "8212": "-",        # —
        "8211": "-",        # –
        "231": "c",         # ç
        "241": "n",         # ñ
        "225": "a",         # á
        "233": "e",         # é
        "237": "i",         # í
        "243": "o",         # ó
        "250": "u",         # ú
        "252": "u",         # ü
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
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_with_truncate_exact(self):
        # "call-me" is 7, "maybe" is 5, so only "call-me" fits in 10
        assert slugify("Call me maybe", truncate=12) == "call-me"

    def test_ascii_with_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("foo bar", truncate=2) is None

    def test_ascii_with_truncate_one_word(self):
        # Only "foo" fits in 3
        assert slugify("foo bar", truncate=3) == "foo"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "nihao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_single_char(self):
        # ignore as string, not list
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_punctuation_ignored(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_unicode_with_nonlatin_letters(self):
        # "Señor" => "senor"
        assert slugify("Señor") == "senor"

    def test_unicode_with_accented_letters(self):
        # "fiancé" => "fiance"
        assert slugify("fiancé") == "fiance"

    def test_unicode_with_multiple_transliterations(self):
        # "¡Hola, señor!" => "hola-senor"
        assert slugify("¡Hola, señor!") == "hola-senor"

    def test_unicode_with_dash_transliteration(self):
        # em dash (8212) mapped to "-"
        assert slugify("foo—bar") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_no_valid_slug(self):
        # Only ignored chars, but after cleanup, nothing left
        assert slugify("!!!", ignore="!") is None

    def test_all_ignored_chars(self):
        # All chars are ignored, so they remain
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_fit(self):
        # "foo-bar" is 7, truncate=7
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_with_separator(self):
        # "foo-bar-baz", truncate=8, only "foo-bar" fits (7)
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_with_ignored_chars(self):
        # "你好-shi-jie", truncate=6, only "你好" fits
        assert slugify("你好，世界", ignore=["你", "好"], truncate=6) == "你好"

    def test_truncate_with_separator_longer(self):
        # separator="__", "foo__bar__baz", truncate=9, only "foo__bar" fits (8)
        assert slugify("foo bar baz", separator="__", truncate=9) == "foo__bar"

    def test_separator_is_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_ignore_and_separator_overlap(self):
        # ignore="_", separator="_"
        assert slugify("foo_bar", ignore="_", separator="_") == "foo_bar"

    def test_ignore_unicode_char(self):
        # ignore "你", so it remains, rest transliterated
        assert slugify("你好", ignore="你") == "你-hao"

class TestSlugifyFileHandling:
    def test_missing_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove slugify_data.json and check for FileNotFoundError
        data_path = Path("slugify_data.json")
        if data_path.exists():
            data_path.unlink()
        with pytest.raises(FileNotFoundError):
            slugify("foo")

    def test_invalid_utf8_input(self):
        # Python str is always valid Unicode, so this is not applicable.
        # But we can check that bytes input raises TypeError
        with pytest.raises(TypeError):
            slugify(b"\xff\xfe")

class TestSlugifyNormalization:
    def test_nfkc_normalization(self):
        # "ﬁ" (U+FB01) is the ligature for "fi"
        # It should normalize to "fi"
        assert slugify("ﬁancé") == "fiance"

    def test_nfkc_with_combining_marks(self):
        # "e\u0301" is "e" + combining acute accent, should become "e"
        assert slugify("Cafe\u0301") == "cafe"

class TestSlugifyDocumentationExamples:
    def test_example_hello_world(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_example_madam_im_adam(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_example_studly_caps(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_example_call_me_maybe(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_example_nihao_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"