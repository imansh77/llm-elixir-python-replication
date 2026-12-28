# test_slugify.py

import json
import os
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_data_file(tmp_path, monkeypatch):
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
        # "你好" => "NiHao" (from test data), then lowercased and separated
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "你好 world" => "NiHao world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "NiHaoShiJie" (punctuation removed), then lowercased and separated
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好ShiJie" -> "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_ascii(self):
        # ignore ["!"], so "Hello!" => "hello!"
        assert slugify("Hello!", ignore=["!"]) == "hello!"

    def test_unicode_with_multiple_ignored(self):
        # ignore ["你", "好", "世"], so "你好，世界" => "你好Jie" -> "你好-jie"
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "abcΩ" (Omega not in transliteration data) => "abc"
        assert slugify("abcΩ") == "abc"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me" is 7 chars, "call-me" is 7, truncate=7
        assert slugify("call me", truncate=7) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        # "hello world", truncate=2, "hello" doesn't fit, returns None
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_first_word(self):
        # "hello world", truncate=5, "hello" fits, "world" doesn't
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_multiple_words(self):
        # "call me maybe", truncate=10, "call-me" is 7, "call-me-maybe" is 13
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz", separator="_", truncate=7, "foo_bar" is 7
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode_transliteration(self):
        # "你好 世界", transliterates to "ni-hao-shi-jie", truncate=6, only "ni-hao" fits
        assert slugify("你好 世界", truncate=6) == "ni-hao"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"], becomes "你好-shi-jie", truncate=3, only "你好" fits
        assert slugify("你好，世界", ignore=["你", "好"], truncate=3) == "你好"

    def test_truncate_zero(self):
        # Any input, truncate=0, should return None
        assert slugify("foo bar", truncate=0) is None

class TestSlugifyIgnore:
    def test_ignore_single_ascii(self):
        # ignore ["'"], so "I'm" => "i'm"
        assert slugify("I'm", ignore=["'"]) == "i'm"

    def test_ignore_multiple_ascii(self):
        # ignore ["'", ","], so "Hi, I'm Adam" => "hi, i'm adam" -> "hi,-i'm-adam"
        assert slugify("Hi, I'm Adam", ignore=["'", ","]) == "hi,-i'm-adam"

    def test_ignore_unicode(self):
        # ignore ["ü"], so "für" => "fur" (ü transliterated to u), but if ü is ignored, remains "für"
        assert slugify("für", ignore=["ü"]) == "für"

    def test_ignore_list_and_str_equivalence(self):
        # ignore as string or list
        assert slugify("foo!bar", ignore="!") == "foo!bar"
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_ignore_separator_character(self):
        # ignore ["-"], so "foo-bar" => "foo-bar" (hyphen preserved)
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # All input is ignored, should return the input as is
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate=1, should return "!"
        assert slugify("!!!", ignore=["!"], truncate=1) == "!"

    def test_ignore_and_separator(self):
        # ignore ["!"], separator="_", "foo! bar!" => "foo!_bar!"
        assert slugify("foo! bar!", ignore=["!"], separator="_") == "foo!_bar!"

    def test_ignore_and_lowercase_false(self):
        # ignore ["!"], lowercase=False, "FOO! BAR!" => "FOO!_BAR!"
        assert slugify("FOO! BAR!", ignore=["!"], separator="_", lowercase=False) == "FOO!_BAR!"

    def test_ignore_and_unicode(self):
        # ignore ["你"], "你好" => "你-hao"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_and_unicode_truncate(self):
        # ignore ["你"], "你好 世界", becomes "你-hao-shi-jie", truncate=3, only "你" fits
        assert slugify("你好 世界", ignore=["你"], truncate=3) == "你"

class TestSlugifyInputValidation:
    def test_valid_utf8(self):
        # Input with valid UTF-8, should not raise
        assert slugify("café") == "cafe"

    def test_non_ascii_letters(self):
        # "façade" -> "facade"
        assert slugify("façade") == "facade"

    def test_mixed_ascii_and_unicode(self):
        # "façade 你好" -> "facade-ni-hao"
        assert slugify("façade 你好") == "facade-ni-hao"

    def test_numbers_and_letters(self):
        # "abc 123" -> "abc-123"
        assert slugify("abc 123") == "abc-123"

    def test_numbers_only(self):
        # "12345" -> "12345"
        assert slugify("12345") == "12345"

    def test_symbols_and_numbers(self):
        # "123!@#" -> "123"
        assert slugify("123!@#") == "123"