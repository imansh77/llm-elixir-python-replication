# test_slugify.py

import pytest
import json
import os

from implementation import slugify

import builtins

import unicodedata

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory with
    representative mappings for test coverage.
    """
    data = {
        # Chinese: 你 (20320), 好 (22909), 世 (19990), 界 (30028)
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        # é (233)
        "233": "e",
        # ü (252)
        "252": "u",
        # ñ (241)
        "241": "n",
        # œ (339)
        "339": "oe",
        # å (229)
        "229": "a",
        # ç (231)
        "231": "c",
        # ö (246)
        "246": "o",
        # ß (223)
        "223": "ss",
        # Greek: α (945), β (946)
        "945": "a",
        "946": "b",
        # Cyrillic: Д (1044), а (1072), н (1085), и (1080), л (1083)
        "1044": "D",
        "1072": "a",
        "1085": "n",
        "1080": "i",
        "1083": "l",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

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

    def test_truncate_exact(self):
        # "call-me-maybe" is 13, "call-me" is 7
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_truncate_partial_word(self):
        # "call-me" is 7, "call" is 4
        assert slugify("Call me maybe", truncate=5) == "call"

    def test_truncate_too_small(self):
        # No word fits in 1 char
        assert slugify("Call me maybe", truncate=1) is None

    def test_truncate_zero(self):
        assert slugify("Call me maybe", truncate=0) is None

    def test_truncate_none(self):
        assert slugify("Call me maybe", truncate=None) == "call-me-maybe"

    def test_ignore_single_char(self):
        # Ignore comma, so it remains in output
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_ignore_list_of_chars(self):
        # Ignore both comma and exclamation
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

    def test_ignore_unicode_char(self):
        # Ignore "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_and_separator(self):
        # Ignore "你", use underscore
        assert slugify("你好，世界", separator="_", ignore=["你"]) == "你_hao_shi_jie"

    def test_ignore_and_truncate(self):
        # "你好-shi-jie" -> "你好-shi" if truncate=5 (你好=2, - =1, shi=3, total=6, so only "你好")
        assert slugify("你好，世界", ignore=["你", "好"], truncate=2) == "你好"

    def test_ignore_str(self):
        # ignore="你" as string, not list
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_empty(self):
        # ignore=None should not affect output
        assert slugify("Hello, World!", ignore=None) == "hello-world"

    def test_separator_special_char(self):
        # Separator is a dot
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_multiple_chars(self):
        # Separator is "--"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_and_truncate(self):
        # "foo--bar--baz" (13), truncate=8 -> "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=8) == "foo--bar"

    def test_separator_and_ignore_overlap(self):
        # Separator is "!", ignore is "!"
        assert slugify("foo! bar!", separator="!", ignore="!") == "foo!bar!"

    def test_separator_and_ignore_conflict(self):
        # Separator is "!", ignore is "!"
        assert slugify("foo! bar!", separator="!", ignore=["!"]) == "foo!bar!"

    def test_separator_and_ignore_non_alnum(self):
        # Separator is "_", ignore is "!"
        assert slugify("foo! bar!", separator="_", ignore=["!"]) == "foo!_bar!"

    def test_unicode_transliteration(self):
        # "é" -> "e", "ü" -> "u", "ñ" -> "n"
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore "é", so it remains
        assert slugify("Café", ignore="é") == "café"

    def test_unicode_transliteration_with_separator(self):
        # "œ" -> "oe"
        assert slugify("cœur d'œuvre", separator="_") == "coeur_doeuvre"

    def test_unicode_transliteration_with_truncate(self):
        # "coeur-doeuvre" (13), truncate=6 -> "coeur"
        assert slugify("cœur d'œuvre", truncate=6) == "coeur"

    def test_unicode_mixed_language(self):
        # "你好" -> "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_language_with_ignore(self):
        # Ignore "你"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_greek(self):
        # "αβ" -> "ab"
        assert slugify("αβ") == "ab"

    def test_unicode_cyrillic(self):
        # "Даниил" -> "Daniil"
        assert slugify("Даниил") == "daniil"

    def test_unicode_cyrillic_with_ignore(self):
        # Ignore "и"
        assert slugify("Даниил", ignore="и") == "danиil"

    def test_unicode_with_combining_marks(self):
        # "e\u0301" is "é", should become "e"
        assert slugify("Cafe\u0301") == "cafe"

    def test_unicode_with_combining_marks_and_ignore(self):
        # Ignore "é" (composed), so "é" remains
        assert slugify("Cafe\u0301", ignore="é") == "café"

    def test_non_string_input_raises(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input_raises(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_long_input(self):
        s = "foo bar " * 100
        expected = "foo-bar-" * 99 + "foo-bar"
        expected = expected.rstrip("-")
        assert slugify(s.strip()) == expected

    def test_slug_only_separator(self):
        # Input is only separator after cleaning
        assert slugify(" - ") is None

    def test_slug_with_numbers(self):
        assert slugify("Python 3.10!") == "python-310"

    def test_slug_with_numbers_and_ignore(self):
        assert slugify("Python 3.10!", ignore=".") == "python-3.10"

    def test_slug_with_multiple_ignored_chars(self):
        # Ignore "!", ".", "3"
        assert slugify("Python 3.10!", ignore=["!", ".", "3"]) == "python-3.10"

    def test_slug_with_all_ignored_chars(self):
        # Ignore all chars, so output is original
        s = "abc!@#"
        assert slugify(s, ignore=list(s)) == s

    def test_slug_with_separator_in_ignore(self):
        # Separator is "_", ignore is "_"
        assert slugify("foo_bar", separator="_", ignore="_") == "foo_bar"

    def test_slug_with_separator_and_ignored_unicode(self):
        # Separator is "-", ignore is "ü"
        assert slugify("für", separator="-", ignore="ü") == "für"

    def test_slug_with_separator_and_ignored_unicode_and_truncate(self):
        # "für-münchen" (11), ignore "ü", truncate=4 -> "für"
        assert slugify("für münchen", ignore="ü", truncate=4) == "für"

    def test_slug_with_separator_and_ignored_unicode_and_truncate_none_fit(self):
        # "für-münchen" (11), ignore "ü", truncate=1 -> None
        assert slugify("für münchen", ignore="ü", truncate=1) is None

    def test_slug_with_separator_and_ignored_unicode_and_truncate_partial(self):
        # "für-münchen" (11), ignore "ü", truncate=7 -> "für"
        assert slugify("für münchen", ignore="ü", truncate=7) == "für"

    def test_slug_with_separator_and_ignored_unicode_and_truncate_full(self):
        # "für-münchen" (11), ignore "ü", truncate=20 -> "für-münchen"
        assert slugify("für münchen", ignore="ü", truncate=20) == "für-münchen"