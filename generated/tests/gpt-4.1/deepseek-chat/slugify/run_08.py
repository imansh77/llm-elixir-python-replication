# test_slugify.py

import json
import os
import pytest
from pathlib import Path
from unittest import mock

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’
    }
    file_path = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    orig_cwd = os.getcwd()
    os.chdir(file_path.parent)
    yield
    os.chdir(orig_cwd)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase_preserved(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        # "call-me" is 7, "maybe" is 5, so only "call-me" fits in 7+1+5=13, but truncate=7+1=8
        assert slugify("Call me maybe", truncate=8) == "call-me"

    def test_ascii_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("foo bar", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        assert slugify("foo bar", truncate=3) == "foo"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_whitespace(self):
        assert slugify("    ") is None

    def test_ascii_separator_multi(self):
        assert slugify("foo bar", separator="__") == "foo__bar"

    def test_ascii_separator_special(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你(20320): Ni, 好(22909): Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii(self):
        # 你(20320): Ni, 好(22909): Hao
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # 你(20320): Ni, 好(22909): Hao, ，(65292): not in map, replaced by separator
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accent(self):
        # é(233): e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü(252): u
        assert slugify("für") == "fur"

    def test_unicode_with_apostrophe(self):
        # ’(8217): '
        assert slugify("l’année") == "l-annee"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # Ignore "你", so it is preserved, 好(22909): Hao
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_list_chars(self):
        # Ignore "你" and "好", both preserved
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_ignore_mixed_ascii_unicode(self):
        # Ignore "你", "!", so "你" preserved, "!" preserved
        assert slugify("你!好!", ignore=["你", "!"]) == "你-hao!"

    def test_ignore_punctuation(self):
        # Ignore ",", so comma is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_separator_char(self):
        # Ignore "-", so hyphens are preserved, not replaced
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_truncate(self):
        # Ignore "你", so "你" preserved, "hao" fits in 4, so "你-hao" is 5, truncate=5
        assert slugify("你好", ignore="你", truncate=5) == "你"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # All chars are ignored, so preserved
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_whitespace(self):
        # Only ignored chars and whitespace, whitespace removed
        assert slugify(" ! ! ", ignore="!") == "!!"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo" fits in 3
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo-bar" is 7, truncate=7
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_with_ignored(self):
        # "你-hao" is 5, truncate=5, only "你" fits
        assert slugify("你好", ignore="你", truncate=5) == "你"

    def test_separator_not_alphanumeric(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="✓") == "foo✓bar"

class TestSlugifyFileNotFound:
    def test_missing_slugify_data_json(self, tmp_path):
        # Remove slugify_data.json if present
        data_path = Path("slugify_data.json")
        if data_path.exists():
            data_path.unlink()
        with pytest.raises(FileNotFoundError):
            slugify("foo")