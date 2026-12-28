# test_slugify.py

import json
import pytest
import unicodedata
from pathlib import Path
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture
def translit_map():
    # Example transliteration map for test coverage
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "'",        # ’
    }

@pytest.fixture
def mock_slugify_data(monkeypatch, translit_map):
    # Patch open() for slugify_data.json to return our translit_map
    json_data = json.dumps(translit_map)
    m = mock.mock_open(read_data=json_data)
    monkeypatch.setattr(builtins, "open", m)
    # Patch Path to always point to a dummy file (since open is mocked)
    monkeypatch.setattr(Path, "open", m)
    return m

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_slugify_data):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_slugify_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self, mock_slugify_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self, mock_slugify_data):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self, mock_slugify_data):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_only_punctuation_returns_none(self, mock_slugify_data):
        assert slugify("!!!...,,,") is None

    def test_empty_string_returns_none(self, mock_slugify_data):
        assert slugify("") is None

    def test_only_whitespace_returns_none(self, mock_slugify_data):
        assert slugify("    ") is None

    def test_separator_collapse(self, mock_slugify_data):
        assert slugify("foo---bar", separator="-") == "foo-bar"

    def test_separator_strip(self, mock_slugify_data):
        assert slugify("---foo---bar---", separator="-") == "foo-bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self, mock_slugify_data):
        # "你好" => "Ni-Hao" (from translit_map), then lowercased
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self, mock_slugify_data):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self, mock_slugify_data):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_combining_marks(self, mock_slugify_data):
        # "é" (e + combining acute) should become "e"
        s = "e\u0301"
        assert slugify(s) == "e"

    def test_unicode_with_diacritics(self, mock_slugify_data):
        # "Café" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self, mock_slugify_data):
        # "für" (ü -> u)
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_transliterations(self, mock_slugify_data):
        # "nihao世界" => "nihao-shi-jie"
        assert slugify("nihao世界") == "nihao-shi-jie"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self, mock_slugify_data):
        # Ignore "你", so it remains, "你好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_multiple_chars_list(self, mock_slugify_data):
        # Ignore ["你", "好"], so both remain, "你好世界" => "你好-shi-jie"
        assert slugify("你好世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self, mock_slugify_data):
        # Ignore comma, so it remains in output
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_unicode_punctuation(self, mock_slugify_data):
        # Ignore unicode comma (U+FF0C)
        s = "foo，bar"
        assert slugify(s, ignore="，") == "foo，bar"

    def test_ignore_and_separator(self, mock_slugify_data):
        # Ignore "!", so it remains, but spaces become separator
        assert slugify("hello! world!", ignore="!") == "hello! world!"

    def test_ignore_and_truncate(self, mock_slugify_data):
        # Ignore "你", truncate to 4, should keep "你-hao"
        assert slugify("你好世界", ignore="你", truncate=4) == "你-hao"

class TestSlugifyTruncate:
    def test_truncate_exact(self, mock_slugify_data):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self, mock_slugify_data):
        # "foo bar baz" truncated to 3: only "foo"
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_too_small(self, mock_slugify_data):
        # "foo bar" truncated to 1: no word fits, returns None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_word_boundary(self, mock_slugify_data):
        # "foo bar baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator(self, mock_slugify_data):
        # "foo bar baz" truncated to 6: only "foo"
        assert slugify("foo bar baz", truncate=6) == "foo"

    def test_truncate_with_ignore(self, mock_slugify_data):
        # "你好世界", ignore "你", truncate=5: "你-hao"
        assert slugify("你好世界", ignore="你", truncate=5) == "你-hao"

class TestSlugifyEdgeCases:
    def test_all_ignored_returns_none(self, mock_slugify_data):
        # All chars ignored, but after cleanup, only ignored remain, so not None
        assert slugify("!!!", ignore="!") == "!"

    def test_all_invalid_returns_none(self, mock_slugify_data):
        # Only invalid chars, none ignored
        assert slugify("!!!") is None

    def test_separator_is_space(self, mock_slugify_data):
        # Separator is space
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_underscore(self, mock_slugify_data):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_is_multi_char(self, mock_slugify_data):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_long_input(self, mock_slugify_data):
        s = "The quick brown fox jumps over the lazy dog 你好世界"
        expected = "the-quick-brown-fox-jumps-over-the-lazy-dog-ni-hao-shi-jie"
        assert slugify(s) == expected

    def test_non_ascii_letters(self, mock_slugify_data):
        # "façade" (ç -> c)
        assert slugify("façade") == "facade"

    def test_apostrophe_handling(self, mock_slugify_data):
        # "rock'n'roll" -> "rocknroll"
        assert slugify("rock'n'roll") == "rocknroll"

    def test_unicode_apostrophe(self, mock_slugify_data):
        # "rock’n’roll" (U+2019) -> "rocknroll"
        s = "rock\u2019n\u2019roll"
        assert slugify(s) == "rocknroll"

    def test_ignore_unicode_apostrophe(self, mock_slugify_data):
        # "rock’n’roll" with ignore="’" (U+2019)
        s = "rock\u2019n\u2019roll"
        assert slugify(s, ignore="’") == "rock’n’roll"

    def test_ignore_and_ascii_apostrophe(self, mock_slugify_data):
        # "rock'n'roll" with ignore="'"
        assert slugify("rock'n'roll", ignore="'") == "rock'n'roll"

    def test_truncate_removes_all(self, mock_slugify_data):
        # "foo bar" truncated to 1: None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_ignored_chars(self, mock_slugify_data):
        # "foo! bar!" with ignore="!", truncate=7: "foo! bar"
        assert slugify("foo! bar!", ignore="!", truncate=7) == "foo! bar"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self, mock_slugify_data):
        # Should handle valid unicode input
        s = "你好".encode("utf-8").decode("utf-8")
        assert slugify(s) == "ni-hao"

    def test_none_input(self, mock_slugify_data):
        assert slugify(None) is None

    def test_numeric_input(self, mock_slugify_data):
        # Numbers should be preserved
        assert slugify("abc 123 def") == "abc-123-def"

    def test_mixed_alnum_and_symbols(self, mock_slugify_data):
        assert slugify("foo@bar#baz") == "foo-bar-baz"