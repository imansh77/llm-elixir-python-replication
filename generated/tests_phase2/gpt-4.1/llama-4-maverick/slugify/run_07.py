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
    Creates a slugify_data.json file in the working directory with known mappings.
    """
    data = {
        # Chinese: 你 (20320), 好 (22909), 世 (19990), 界 (30028)
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        # é (233)
        "233": "e",
        # ö (246)
        "246": "o",
        # ü (252)
        "252": "u",
        # ñ (241)
        "241": "n",
        # Polish ł (322)
        "322": "l",
        # Russian Я (1071)
        "1071": "Ya",
        # Russian я (1103)
        "1103": "ya",
        # Greek α (945)
        "945": "a",
        # Greek β (946)
        "946": "b",
        # Greek γ (947)
        "947": "g",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Change working directory so implementation loads this file
    monkeypatch.chdir(tmp_path)
    # Force reload of TRANSLITERATION_DATA in implementation
    import importlib
    import implementation
    importlib.reload(implementation)
    yield
    # No cleanup needed; tmp_path is isolated


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_separator_option(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_exact(self):
        # "call-me-maybe" is 13, "call-me" is 7
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "call-me-maybe" is 13, "call" is 4, "me" is 2, "maybe" is 5
        # truncate=2, no word fits
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "call" is 4, truncate=4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_with_separator(self):
        # "foo-bar-baz", truncate=7, "foo-bar" (3+1+3=7)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_removes_trailing_separator(self):
        # "foo-bar-", truncate=8, should be "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_leading_and_trailing_whitespace(self):
        assert slugify("   hello world   ") == "hello-world"

    def test_multiple_repeated_separators(self):
        assert slugify("foo    bar") == "foo-bar"
        assert slugify("foo    bar", separator="__") == "foo__bar"

    def test_separator_with_special_char(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_with_unicode(self):
        assert slugify("foo bar", separator="✓") == "foo✓bar"


class TestSlugifyUnicodeTransliteration:
    def test_unicode_latin_accented(self):
        # é -> e, ö -> o, ü -> u, ñ -> n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_polish(self):
        # ł -> l
        assert slugify("Zażółć gęślą jaźń") == "zazolc-gesla-jazn"

    def test_unicode_russian(self):
        # Я -> Ya, я -> ya
        assert slugify("Я люблю я") == "ya-lyublyu-ya"

    def test_unicode_greek(self):
        # α -> a, β -> b, γ -> g
        assert slugify("αβγ") == "abg"

    def test_mixed_language(self):
        # "你好" => "nihao"
        assert slugify("你好") == "nihao"

    def test_mixed_language_with_ascii(self):
        # "你好 world" => "nihao-world"
        assert slugify("你好 world") == "nihao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "nihao-shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_characters_str(self):
        # ignore "你", so "你好，世界" => "你hao-shijie"
        assert slugify("你好，世界", ignore="你") == "你hao-shijie"

    def test_unicode_with_ignored_and_separator(self):
        # ignore ["你"], separator="_"
        assert slugify("你好，世界", ignore=["你"], separator="_") == "你hao_shijie"

    def test_unicode_with_ignored_and_truncate(self):
        # ignore ["你"], truncate=5, "你hao-shijie" -> "你hao"
        assert slugify("你好，世界", ignore=["你"], truncate=5) == "你hao"

    def test_unicode_with_ignored_and_lowercase_false(self):
        # ignore ["你"], lowercase=False
        assert slugify("你好，世界", ignore=["你"], lowercase=False) == "你Hao-ShiJie"

    def test_unicode_with_ignored_and_separator_empty(self):
        # ignore ["你"], separator=""
        assert slugify("你好，世界", ignore=["你"], separator="") == "你haoshijie"

    def test_unicode_with_ignored_and_separator_special(self):
        # ignore ["你"], separator="*"
        assert slugify("你好，世界", ignore=["你"], separator="*") == "你hao*shijie"

    def test_unicode_with_ignored_and_truncate_too_small(self):
        # ignore ["你"], truncate=1, no word fits
        assert slugify("你好，世界", ignore=["你"], truncate=1) is None

    def test_unicode_with_ignored_and_truncate_exact(self):
        # ignore ["你"], truncate=4, "你hao" fits
        assert slugify("你好，世界", ignore=["你"], truncate=4) == "你hao"


class TestSlugifyIgnoreOption:
    def test_ignore_single_char_str(self):
        # ignore="e", so "Hello, World!" => "hello-world"
        assert slugify("Hello, World!", ignore="e") == "hello-world"

    def test_ignore_multiple_chars_str(self):
        # ignore="eo", so "Hello, World!" => "hello-world"
        assert slugify("Hello, World!", ignore="eo") == "hello-world"

    def test_ignore_list_of_chars(self):
        # ignore=["e", "o"], so "Hello, World!" => "hell-world"
        assert slugify("Hello, World!", ignore=["e", "o"]) == "hell-world"

    def test_ignore_punctuation(self):
        # ignore="," so comma is preserved
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_ignore_separator_char(self):
        # ignore="-", so "-" is preserved in output
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_separator_and_custom_separator(self):
        # ignore="_", separator="_"
        assert slugify("foo_bar", ignore="_", separator="_") == "foo_bar"

    def test_ignore_unicode_char(self):
        # ignore="ñ", so "señor" => "senñor"
        assert slugify("señor", ignore="ñ") == "senñor"

    def test_ignore_multiple_unicode_chars(self):
        # ignore=["ñ", "ö"], so "señor München" => "senñor-münchen"
        assert slugify("señor München", ignore=["ñ", "ü"]) == "senñor-münchen"

    def test_ignore_with_truncate(self):
        # ignore="e", "hello world", truncate=7, "hello-w" (but "hello" is 5, "w" is 1)
        assert slugify("hello world", ignore="e", truncate=7) == "hello-w"

    def test_ignore_with_separator_empty(self):
        # ignore="e", separator=""
        assert slugify("hello world", ignore="e", separator="") == "helloworld"

    def test_ignore_with_separator_special(self):
        # ignore="e", separator="*"
        assert slugify("hello world", ignore="e", separator="*") == "hello*world"

    def test_ignore_with_lowercase_false(self):
        # ignore="e", lowercase=False
        assert slugify("Hello World", ignore="e", lowercase=False) == "Hello-World"

    def test_ignore_with_unicode_and_ascii(self):
        # ignore=["你", "e"], "你好, Café" => "你好-cafe"
        assert slugify("你好, Café", ignore=["你", "e"]) == "你好-cafe"


class TestSlugifyEdgeCases:
    def test_only_ignored_chars_returns_none(self):
        # input is "!!!", ignore="!", so output is None
        assert slugify("!!!", ignore="!") is None

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_only_ignored_and_spaces_returns_none(self):
        assert slugify("   !!!   ", ignore="!") is None

    def test_separator_is_ignored_char(self):
        # separator="_", ignore="_", input "foo_bar" => "foo_bar"
        assert slugify("foo_bar", separator="_", ignore="_") == "foo_bar"

    def test_separator_is_unicode(self):
        # separator="✓"
        assert slugify("foo bar", separator="✓") == "foo✓bar"

    def test_separator_is_punctuation(self):
        # separator=".", should be allowed
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_removed_if_not_between_words(self):
        # "foo", separator="-", truncate=3, should be "foo"
        assert slugify("foo", truncate=3) == "foo"

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1, no word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3, "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_ignored_char(self):
        # "foo bar", ignore="o", truncate=4, "foo" (with o ignored)
        assert slugify("foo bar", ignore="o", truncate=4) == "foo"

    def test_truncate_with_separator_and_ignored(self):
        # "foo bar baz", ignore="a", separator="_", truncate=7, "foo_bar"
        assert slugify("foo bar baz", ignore="a", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self):
        # "你好，世界", truncate=4, "niha"
        assert slugify("你好，世界", truncate=4) == "niha"

    def test_truncate_with_unicode_and_separator(self):
        # "你好，世界", separator="_", truncate=7, "nihao_shi"
        assert slugify("你好，世界", separator="_", truncate=7) == "nihao_shi"

    def test_truncate_with_unicode_and_ignored(self):
        # "你好，世界", ignore="你", truncate=4, "你hao"
        assert slugify("你好，世界", ignore="你", truncate=4) == "你hao"