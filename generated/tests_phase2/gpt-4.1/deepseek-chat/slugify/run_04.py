# test_slugify.py

import json
import os
import pytest
from pathlib import Path

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for each test.
    The file contains mappings for:
        "20320": "Ni "
        "22909": "Hao "
        "19990": "Shi "
        "30028": "Jie "
        "233": "e"
        "252": "u"
        "246": "o"
    """
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
        "233": "e",
        "252": "u",
        "246": "o",
    }
    file_path = tmp_path / "slugify_data.json"
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield
    # Cleanup handled by tmp_path fixture

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        # "call-me-maybe" is 13, "call-me" is 7, "call-me-maybe"[:10] would break word
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "call-me" is 7, "call" is 4, "me" is 2, so truncate=2 returns None
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "call" is 4, so truncate=4 returns "call"
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_zero(self):
        assert slugify("Call me maybe", truncate=0) is None

    def test_truncate_separator_handling(self):
        # "foo-bar-baz", truncate=7: "foo-bar" (3+1+3=7)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_separator_empty(self):
        # "foobarbaz", truncate=5: "fooba"
        assert slugify("foo bar baz", separator="", truncate=5) == "fooba"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "é" (233) -> "e"
        assert slugify("Café") == "cafe"

    def test_unicode_umlaut(self):
        # "ü" (252) -> "u", "ö" (246) -> "o"
        assert slugify("für Öl") == "fur-ol"

    def test_mixed_language(self):
        # "你好" (20320,22909) -> "Ni Hao", then lowercased and spaces to "-"
        assert slugify("你好") == "ni-hao"

    def test_mixed_language_with_ascii(self):
        # "你好, world!" -> "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_chinese_with_punctuation(self):
        # "你好，世界" (20320,22909,19990,30028) -> "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # ignore ["你", "好"], so "你好，世界" -> "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # ignore "你", so "你好" -> "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_with_ignored_and_ascii(self):
        # ignore ["你"], "你好, world!" -> "你-hao-world"
        assert slugify("你好, world!", ignore=["你"]) == "你-hao-world"

    def test_unicode_with_separator_and_ignore(self):
        # ignore ["你"], separator="_"
        assert slugify("你好，世界", separator="_", ignore=["你"]) == "你_hao_shi_jie"

    def test_unicode_with_truncate(self):
        # "ni-hao-shi-jie", truncate=5: "ni-hao"
        assert slugify("你好，世界", truncate=5) == "ni-hao"

    def test_unicode_with_truncate_too_small(self):
        # "ni-hao-shi-jie", truncate=2: None
        assert slugify("你好，世界", truncate=2) is None

class TestSlugifyIgnoreOption:
    def test_ignore_ascii_punctuation(self):
        # ignore ",", so it is preserved
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_ignore_multiple_ascii(self):
        # ignore [",", "!"]
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

    def test_ignore_space(self):
        # ignore " ", so spaces are preserved
        assert slugify("foo bar", ignore=" ") == "foo bar"

    def test_ignore_separator(self):
        # ignore "-", so dashes are preserved as-is
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_unicode_and_ascii(self):
        # ignore ["你", ","]
        assert slugify("你好, world!", ignore=["你", ","]) == "你-hao,-world"

    def test_ignore_empty_list(self):
        # ignore=[]
        assert slugify("Hello, World!", ignore=[]) == "hello-world"

    def test_ignore_empty_string(self):
        # ignore=""
        assert slugify("Hello, World!", ignore="") == "hello-world"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All characters are ignored, so output is the same as input
        assert slugify("abc", ignore=["a", "b", "c"]) == "abc"

    def test_all_ignored_and_punctuation(self):
        # All characters and punctuation are ignored
        assert slugify("a,b.c!", ignore=["a", "b", "c", ",", ".", "!"]) == "a,b.c!"

    def test_only_ignored_punctuation(self):
        # Only punctuation, but ignored, so output is the punctuation
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_space(self):
        # Only spaces, but ignored, so output is spaces
        assert slugify("   ", ignore=" ") == "   "

    def test_separator_is_space(self):
        # separator=" ", so spaces are used
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_unicode(self):
        # separator="★"
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_separator_is_multi_char(self):
        # separator="--"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_and_truncate(self):
        # "foo--bar--baz", truncate=7: "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=7) == "foo--bar"

    def test_separator_and_truncate_multi_char(self):
        # "foo--bar--baz", truncate=10: "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=10) == "foo--bar"

    def test_separator_and_truncate_exact(self):
        # "foo--bar--baz", truncate=12: "foo--bar--baz"
        assert slugify("foo bar baz", separator="--", truncate=12) == "foo--bar--baz"

class TestSlugifyInvalidJson:
    @pytest.fixture
    def invalid_json_file(self, tmp_path, monkeypatch):
        file_path = tmp_path / "slugify_data.json"
        file_path.write_text("{invalid json", encoding="utf-8")
        monkeypatch.chdir(tmp_path)
        yield

    def test_invalid_json_fallback(self, invalid_json_file):
        # Should fallback to empty transliteration map, so "é" is not replaced
        # "Café" -> "caf" + "e" (if transliteration), else "caf" + "e" (from NFKD)
        # NFKD of "é" is "e" + accent, so accent is dropped, so "cafe"
        assert slugify("Café") == "cafe"

    def test_missing_json_fallback(self, tmp_path, monkeypatch):
        # No slugify_data.json present
        monkeypatch.chdir(tmp_path)
        assert slugify("Café") == "cafe"