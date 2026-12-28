# test_slugify.py

import os
import json
import pytest
from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    # Minimal transliteration data for tests
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_separator_multi_character(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_single_character(self):
        # ignore "你", so "你好，世界" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "abcΩ" (Omega not in data) => "abc"
        assert slugify("abcΩ") == "abc"

    def test_unicode_with_accented_characters(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accented(self):
        # "München" => "munchen"
        assert slugify("München") == "munchen"

    def test_unicode_with_multiple_diacritics(self):
        # "Señor" => "senor"
        assert slugify("Señor") == "senor"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me" is 7, "call-me" is 7, truncate=7
        assert slugify("call me", truncate=7) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        # "hello world", truncate=2, "hello" doesn't fit
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_one_word(self):
        # "foo bar baz", truncate=3, only "foo" fits
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_multiple_words(self):
        # "foo bar baz", truncate=7, "foo-bar" fits (3+1+3=7)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz", separator="_", truncate=7, "foo_bar" (3+1+3=7)
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self):
        # "你好 世界", transliterates to "ni-hao-shi-jie" (2+1+3+1+3+1+3=14)
        # truncate=5, only "ni" fits
        assert slugify("你好 世界", truncate=2) is None
        assert slugify("你好 世界", truncate=3) == "ni"
        assert slugify("你好 世界", truncate=5) == "ni"
        assert slugify("你好 世界", truncate=6) == "ni"
        assert slugify("你好 世界", truncate=7) == "ni-hao"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"], becomes "你好-shi-jie"
        # truncate=2, only "你好" fits
        assert slugify("你好，世界", ignore=["你", "好"], truncate=2) == "你好"
        # truncate=5, only "你好" fits
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"
        # truncate=7, "你好-shi" fits
        assert slugify("你好，世界", ignore=["你", "好"], truncate=7) == "你好-shi"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore="," so comma is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list_of_punctuation(self):
        # ignore=[",", "!"]
        assert slugify("foo, bar! baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_unicode_character(self):
        # ignore="你", so "你" is preserved, "你好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_multiple_unicode_characters(self):
        # ignore=["你", "好"], so both are preserved
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_ignore_and_separator(self):
        # ignore="," and custom separator
        assert slugify("foo, bar, baz", ignore=",", separator="_") == "foo,bar,baz"

    def test_ignore_and_truncate(self):
        # ignore="," and truncate
        assert slugify("foo, bar, baz", ignore=",", truncate=7) == "foo,bar"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # All input is ignored, so slug is input
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate cuts it
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_ignore_and_no_alphanum(self):
        # Only ignored chars, returns them
        assert slugify(".,,", ignore=[",", "."]) == ".,,"

    def test_ignore_and_empty_result(self):
        # Input is punctuation, ignore is unrelated, returns None
        assert slugify("!!!", ignore=".") is None

    def test_separator_is_empty_string(self):
        # All words joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_non_ascii(self):
        # Separator is non-ascii, but slug only contains ascii and separator
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_truncate_zero(self):
        # truncate=0, nothing fits
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        # truncate=1, only single-letter word fits
        assert slugify("a b c", truncate=1) == "a"

    def test_truncate_too_small_for_any_word(self):
        # "foo bar", truncate=2, no word fits
        assert slugify("foo bar", truncate=2) is None

    def test_truncate_with_separator_length(self):
        # "foo bar baz", truncate=6, "foo-bar" (3+1+3=7) doesn't fit, only "foo"
        assert slugify("foo bar baz", truncate=6) == "foo"