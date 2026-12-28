# test_slugify.py

import json
import os
import pytest
from pathlib import Path

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for transliteration.
    """
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
        "8217": "",       # ’ (apostrophe)
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield
    # Cleanup handled by tmp_path fixture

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
        # "call-me" is 7, "maybe" is 5, so only "call-me" fits in 10
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        # Only "call" fits in 4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_zero(self):
        assert slugify("Call me maybe", truncate=0) is None

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_ascii_separator_strip(self):
        # Should not have leading/trailing separators
        assert slugify("   foo   bar   ", separator="_") == "foo_bar"

    def test_ascii_separator_repeated(self):
        # Should not have repeated separators
        assert slugify("foo   bar   baz", separator="--") == "foo--bar--baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao"
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_mixed_ascii(self):
        # "Hello 你好" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "nihao-shijie" (comma removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ignored_chars(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你hao-shijie"

    def test_unicode_with_ignored_and_separator(self):
        # ignore ["你"], separator="_"
        assert slugify("你好，世界", ignore=["你"], separator="_") == "你hao_shijie"

    def test_unicode_with_non_ascii_ignored(self):
        # "Café" with ignore "é" (which is mapped to "e" in translit map)
        assert slugify("Café", ignore="é") == "café"

    def test_unicode_with_non_ascii_transliteration(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_non_ascii(self):
        # "München" => "munchen"
        assert slugify("München") == "munchen"

    def test_unicode_with_multiple_non_ascii_ignored(self):
        # "München", ignore "ü" => "münchen"
        assert slugify("München", ignore="ü") == "münchen"

    def test_unicode_with_non_ascii_and_separator(self):
        # "Señor" => "senor"
        assert slugify("Señor") == "senor"

    def test_unicode_with_non_ascii_and_separator_and_ignore(self):
        # "Señor", ignore "ñ" => "señor"
        assert slugify("Señor", ignore="ñ") == "señor"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # "foo!bar" with ignore "!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_punctuation(self):
        # "foo!bar?baz" with ignore ["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_and_truncate(self):
        # "foo! bar? baz" with ignore ["!", "?"], truncate=7 => "foo!bar"
        assert slugify("foo! bar? baz", ignore=["!", "?"], truncate=7) == "foo!bar"

    def test_ignore_and_separator(self):
        # "foo! bar? baz" with ignore ["!", "?"], separator="_" => "foo!_bar?_baz"
        assert slugify("foo! bar? baz", ignore=["!", "?"], separator="_") == "foo!_bar?_baz"

    def test_ignore_unicode(self):
        # "你好，世界", ignore="世" => "nihao-世界"
        assert slugify("你好，世界", ignore="世") == "nihao-世界"

    def test_ignore_unicode_and_ascii(self):
        # "你好, world!", ignore=["你", "!"] => "你hao-world!"
        assert slugify("你好, world!", ignore=["你", "!"]) == "你hao-world!"

class TestSlugifyEdgeCases:
    def test_only_ignored(self):
        # Only ignored chars, should return them as slug
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_spaces(self):
        # Only ignored chars and spaces, should return ignored chars
        assert slugify("! ! !", ignore="!") == "!!!"

    def test_only_ignored_and_punctuation(self):
        # Only ignored chars and other punctuation, should return ignored chars
        assert slugify("!@#", ignore="!") == "!"

    def test_empty_after_cleanup(self):
        # All chars removed, returns None
        assert slugify("...") is None

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo" fits in 3
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo-bar" is 7, "bar" is 3, so only "foo" fits in 3
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_ignored(self):
        # "foo! bar", ignore "!", truncate=5 => "foo!"
        assert slugify("foo! bar", ignore="!", truncate=5) == "foo!"

    def test_truncate_with_unicode(self):
        # "你好 世界", transliterates to "nihao-shijie", truncate=5 => "nihao"
        assert slugify("你好 世界", truncate=5) == "nihao"

    def test_truncate_with_unicode_and_ignore(self):
        # "你好 世界", ignore="你", transliterates to "你hao-shijie", truncate=5 => "你hao"
        assert slugify("你好 世界", ignore="你", truncate=5) == "你hao"

class TestSlugifySeparator:
    def test_separator_is_space(self):
        # Should replace whitespace with space, but not collapse
        assert slugify("foo   bar", separator=" ") == "foo bar"

    def test_separator_is_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_is_dot(self):
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_unicode(self):
        # Unicode separator, e.g., "•"
        assert slugify("foo bar", separator="•") == "foo•bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_strip_leading_trailing(self):
        # Should not have leading/trailing separators
        assert slugify("   foo   bar   ", separator="_") == "foo_bar"

class TestSlugifyCasing:
    def test_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"

    def test_lowercase_false(self):
        assert slugify("FOO BAR", lowercase=False) == "FOO-BAR"

    def test_lowercase_with_unicode(self):
        assert slugify("MÜNCHEN") == "munchen"

    def test_lowercase_false_with_unicode(self):
        assert slugify("MÜNCHEN", lowercase=False) == "MUNCHEN"

class TestSlugifyNormalization:
    def test_nfkc_normalization(self):
        # Fullwidth "ＡＢＣ" should normalize to "abc"
        assert slugify("ＡＢＣ") == "abc"

    def test_nfkc_with_ignored(self):
        # Fullwidth "！" (U+FF01) is normalized to "!" (U+0021)
        assert slugify("！foo！", ignore="!") == "!foo!"

    def test_nfkc_with_unicode_and_ascii(self):
        # "ｅ́" (e + combining acute) should normalize to "e"
        assert slugify("é") == "e"

    def test_nfkc_with_unicode_and_ignored(self):
        # "ｅ́" (e + combining acute), ignore "é" (U+00E9)
        assert slugify("é", ignore="é") == "é"