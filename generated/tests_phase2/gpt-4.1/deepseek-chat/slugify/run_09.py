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
    The file contains mappings for:
        - "20320": "Ni "   # 你
        - "22909": "Hao "  # 好
        - "19990": "Shi "  # 世
        - "30028": "Jie "  # 界
        - "233": "e"       # é
        - "252": "u"       # ü
        - "8217": "'"      # ’ (right single quote)
    """
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
        "233": "e",
        "252": "u",
        "8217": "'",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Change working directory to tmp_path for the test
    old_cwd = os.getcwd()
    monkeypatch.chdir(tmp_path)
    yield
    monkeypatch.chdir(old_cwd)


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact_word(self):
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == "ca"

    def test_ascii_truncate_separator_edge(self):
        # Truncate lands on separator, should strip trailing separator
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_punctuation_only(self):
        assert slugify("!!!") is None

    def test_ascii_whitespace_only(self):
        assert slugify("    ") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_custom_separator(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multiple_chars(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_ascii_separator_special_char(self):
        # Separator is a digit, which is allowed
        assert slugify("foo bar", separator="1") == "foo1bar"

    def test_ascii_separator_strip_trailing(self):
        # Truncate lands on separator, should strip trailing separator
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_ascii_ignore_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ascii_ignore_list(self):
        # Ignore both comma and exclamation
        assert slugify("foo,bar!baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ascii_ignore_and_separator(self):
        # Ignore dash, so it is preserved even if it's not the separator
        assert slugify("foo-bar", separator="_", ignore="-") == "foo-bar"

    def test_ascii_ignore_and_truncate(self):
        # Ignore comma, but truncate before it
        assert slugify("foo,bar,baz", ignore=",", truncate=4) == "foo"

    def test_ascii_ignore_and_truncate_on_ignored(self):
        # Truncate lands on ignored char, should not strip it
        assert slugify("foo,bar", ignore=",", truncate=4) == "foo,"

    def test_ascii_ignore_and_lowercase_false(self):
        assert slugify("FOO,BAR", ignore=",", lowercase=False) == "FOO,BAR"


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "Ni Hao " => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "你好 world" => "Ni Hao  world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" => "Ni Hao  Shi  Jie " => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore "你" and "好", so they are preserved, rest transliterated
        # "你好，世界" => "你好 Shi  Jie " => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_and_ascii(self):
        # Ignore "你", rest transliterated
        # "你,好" => "你 Hao " => "你-hao"
        assert slugify("你,好", ignore="你") == "你-hao"

    def test_unicode_transliteration_with_custom_separator(self):
        # "你好，世界" => "ni_hao_shi_jie"
        assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_transliteration_with_truncate(self):
        # "你好，世界" => "ni-hao-shi-jie", truncate=7 => "ni-hao"
        assert slugify("你好，世界", truncate=7) == "ni-hao"

    def test_unicode_transliteration_with_truncate_on_separator(self):
        # "你好，世界" => "ni-hao-shi-jie", truncate=8 => "ni-hao-s"
        assert slugify("你好，世界", truncate=8) == "ni-hao-s"

    def test_unicode_transliteration_with_truncate_too_small(self):
        # "你好" => "ni-hao", truncate=1 => "n"
        assert slugify("你好", truncate=1) == "n"

    def test_unicode_transliteration_with_lowercase_false(self):
        # "你好" => "Ni Hao " => "Ni-Hao"
        assert slugify("你好", lowercase=False) == "Ni-Hao"

    def test_unicode_transliteration_with_uppercase_ascii(self):
        # "ÉCOLE" => "eCOLE"
        assert slugify("ÉCOLE", lowercase=False) == "eCOLE"

    def test_unicode_transliteration_with_ascii_and_unicode(self):
        # "Café" => "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_transliteration_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_transliteration_with_apostrophe(self):
        # "l’école" => "lecole"
        assert slugify("l’école") == "lecole"

    def test_unicode_transliteration_with_right_single_quote(self):
        # "it’s" (with U+2019) => "its"
        s = "it’s"
        assert slugify(s) == "its"

    def test_unicode_transliteration_with_ignored_apostrophe(self):
        # "l’école" with ignore="’" (U+2019)
        s = "l’école"
        assert slugify(s, ignore="’") == "l’ecole"

    def test_unicode_transliteration_with_ignored_ascii_apostrophe(self):
        # "l'ecole" with ignore="'"
        s = "l'ecole"
        assert slugify(s, ignore="'") == "l'ecole"


class TestSlugifyEdgeCases:
    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!") is None

    def test_only_ignored_punctuation(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_unicode(self):
        # Only ignored unicode chars
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) == "f"

    def test_truncate_removes_all_with_separator(self):
        # Truncate too small for any word, but separator is not included
        assert slugify("foo bar", truncate=2) == "fo"

    def test_truncate_removes_all_with_ignored(self):
        # Only ignored chars remain
        assert slugify("foo!", ignore="!", truncate=1) == "f"

    def test_truncate_removes_all_with_only_ignored(self):
        # Only ignored chars remain, and they fit
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_separator_is_ignored_char(self):
        # Separator is also in ignore, so both are preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_is_alphanumeric(self):
        # Separator is a letter, which is allowed
        assert slugify("foo bar", separator="a") == "fooaabar"

    def test_separator_is_unicode(self):
        # Separator is a unicode char not in transliteration map, will be preserved
        assert slugify("foo bar", separator="✓") == "foo✓bar"

    def test_ignore_is_empty_list(self):
        # Ignore is empty, behaves as normal
        assert slugify("foo,bar", ignore=[]) == "foo-bar"

    def test_ignore_is_empty_string(self):
        # Ignore is empty string, behaves as normal
        assert slugify("foo,bar", ignore="") == "foo-bar"

    def test_ignore_is_separator(self):
        # Ignore is the separator, so it is preserved
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap(self):
        # Both separator and ignore are the same, so both are preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap_non_ascii(self):
        # Separator and ignore are both "✓"
        assert slugify("foo✓bar", separator="✓", ignore="✓") == "foo✓bar"

    def test_truncate_with_ignored_separator(self):
        # Truncate lands on ignored separator, should not strip it
        assert slugify("foo-bar", separator="-", ignore="-", truncate=4) == "foo-"

    def test_truncate_with_ignored_separator_and_word(self):
        # Truncate lands after ignored separator and part of next word
        assert slugify("foo-bar", separator="-", ignore="-", truncate=5) == "foo-b"

    def test_truncate_with_ignored_unicode(self):
        # Truncate lands on ignored unicode char
        assert slugify("你好", ignore="你", truncate=2) == "你"

    def test_truncate_with_ignored_unicode_and_ascii(self):
        # Truncate lands after ignored unicode char and ascii
        assert slugify("你好foo", ignore="你", truncate=4) == "你好f"

    def test_truncate_with_ignored_unicode_and_separator(self):
        # Truncate lands after ignored unicode char and separator
        assert slugify("你好 foo", ignore="你", truncate=3) == "你好"

    def test_truncate_with_ignored_unicode_and_separator2(self):
        # Truncate lands after ignored unicode char and separator
        assert slugify("你好 foo", ignore="你", truncate=4) == "你好-"

    def test_truncate_with_ignored_unicode_and_separator3(self):
        # Truncate lands after ignored unicode char and separator and ascii
        assert slugify("你好 foo", ignore="你", truncate=5) == "你好-f"

    def test_truncate_with_ignored_unicode_and_separator4(self):
        # Truncate lands after ignored unicode char and separator and ascii
        assert slugify("你好 foo", ignore="你", truncate=6) == "你好-fo"

    def test_truncate_with_ignored_unicode_and_separator5(self):
        # Truncate lands after ignored unicode char and separator and ascii
        assert slugify("你好 foo", ignore="你", truncate=7) == "你好-foo"

    def test_truncate_with_ignored_unicode_and_separator6(self):
        # Truncate lands after ignored unicode char and separator and ascii
        assert slugify("你好 foo", ignore="你", truncate=8) == "你好-foo"

    def test_truncate_with_ignored_unicode_and_separator7(self):
        # Truncate longer than needed
        assert slugify("你好 foo", ignore="你", truncate=20) == "你好-foo"


class TestSlugifyFileNotFound:
    def test_missing_slugify_data_json(self, tmp_path, monkeypatch):
        # Remove slugify_data.json if present
        monkeypatch.chdir(tmp_path)
        with pytest.raises(FileNotFoundError):
            slugify("foo")