# test_slugify.py

import pytest
import json
import os
from unittest import mock

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def transliteration_data_file(tmp_path_factory):
    # Minimal transliteration data for test coverage
    data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "252": "u",         # ü
        "8217": "'",        # ’
    }
    file_path = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch the open function in the implementation module to use this file
    with mock.patch("implementation.open", mock.mock_open(read_data=json.dumps(data)), create=True):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == None

    def test_ascii_truncate_exact_word(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_exact_separator(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar", separator="__") == "foo__bar"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好 => NiHao, then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore "你" and "好", so they remain, rest transliterated
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_transliteration_with_ignore_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shijie"

    def test_unicode_with_accented_chars(self):
        assert slugify("Café déjà vu") == "cafe-deja-vu"

    def test_unicode_with_umlaut(self):
        assert slugify("für ölü ü") == "fur-olu-u"

    def test_unicode_with_punctuation_and_ignore(self):
        # Ignore apostrophe
        assert slugify("l’été d’Anna", ignore=["’"]) == "lete-d’anna"

    def test_unicode_with_non_transliterated(self):
        # Character not in transliteration map, should be removed if not alphanumeric
        assert slugify("你好!@#") == "nihao"

    def test_unicode_with_mixed_ignore_and_separator(self):
        assert slugify("你好 世界", ignore=["你"], separator="_") == "你_hao_shijie"

class TestSlugifyEdgeCases:
    def test_truncate_removes_all(self):
        # Each word is 3+ chars, truncate=2, nothing fits
        assert slugify("foo bar baz", truncate=2) is None

    def test_truncate_exact_fit(self):
        # "foo-bar" is 7 chars, truncate=7
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_partial_word(self):
        # Should not break words, so only "foo" fits
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo-bar" is 7, "foo-bar-baz" is 11, truncate=10, should be "foo-bar"
        assert slugify("foo bar baz", truncate=10) == "foo-bar"

    def test_separator_is_removed_if_not_alphanumeric(self):
        # Separator is "!", which is not allowed, so should be removed
        assert slugify("foo bar", separator="!") == "foo-bar"

    def test_ignore_separator_char(self):
        # If separator is in ignore, it should still act as separator
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_ignore_nonexistent_char(self):
        # Ignoring a char not present should not affect output
        assert slugify("foo bar", ignore=["z"]) == "foo-bar"

    def test_ignore_multiple_chars(self):
        # Ignore both "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_ignore_and_truncate(self):
        # "你" is ignored, "hao" is 3, "shi" is 3, "jie" is 3, separator is 1
        # "你-hao" is 5, "你-hao-shi" is 9, truncate=5 should be "你-hao"
        assert slugify("你好 世界", ignore=["你"], truncate=5) == "你-hao"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should handle valid unicode input, not raise
        assert slugify("你好") == "nihao"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_is_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_ignore_is_string(self):
        # ignore="a" should ignore all "a"
        assert slugify("a cat and a hat", ignore="a") == "a-cat-nd-a-hat"

    def test_ignore_is_list(self):
        # ignore=["a", "t"]
        assert slugify("a cat and a hat", ignore=["a", "t"]) == "a-ca-and-a-ha"

    def test_ignore_is_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_is_none(self):
        assert slugify("foo bar", ignore=None) == "foo-bar"