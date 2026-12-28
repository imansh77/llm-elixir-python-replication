# test_slugify.py

import os
import json
import pytest
from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory for all tests.
    """
    # Example transliteration data for common test cases
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "",         # ’ (apostrophe)
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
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
        # "你好" => "NiHao" (from translit_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ascii(self):
        # "Hello 你好" => "Hello NiHao" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (comma is U+FF0C, not in translit_data, so removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accented(self):
        # "Café" => "Cafe" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur" (ü -> u)
        assert slugify("für") == "fur"

    def test_unicode_with_tilde(self):
        # "año" => "ano" (ñ -> n)
        assert slugify("año") == "ano"

class TestSlugifyIgnore:
    def test_ignore_single_character(self):
        # Ignore "你", so it is preserved, "好" is transliterated
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_multiple_characters(self):
        # Ignore both "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_ignore_ascii_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_unicode_punctuation(self):
        # Ignore U+FF0C (fullwidth comma)
        fullwidth_comma = "\uFF0C"
        assert slugify(f"你好{fullwidth_comma}世界", ignore=[fullwidth_comma]) == f"nihao{fullwidth_comma}shijie"

    def test_ignore_as_string(self):
        # ignore="," should preserve comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_with_separator(self):
        # Ignore "你", separator is "_"
        assert slugify("你好 世界", ignore=["你"], separator="_") == "你hao_shijie"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call-me" is 7, "maybe" would exceed 10
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_smaller_than_first_word(self):
        # "hello" is 5, truncate=3, so nothing fits
        assert slugify("hello world", truncate=3) is None

    def test_truncate_just_fits_one_word(self):
        # "hello" is 5, truncate=5
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz", truncate=7, "foo" (3), "bar" (3), 1 separator
        # "foo-bar" is 7
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo__bar__baz", truncate=8, "foo" (3), "bar" (3), "__" (2)
        # "foo__bar" is 8
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

    def test_truncate_with_ignore(self):
        # "你hao-shijie", truncate=5, "你hao" (3+2=5)
        assert slugify("你好 世界", ignore=["你"], truncate=5) == "你hao"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        # No word fits in 1 char
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_two(self):
        # No word fits in 2 chars
        assert slugify("foo bar", truncate=2) is None

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All characters are ignored, so preserved
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_but_punctuation_removed(self):
        # If ignore is empty, punctuation is removed
        assert slugify("!!!") is None

    def test_mixed_ignored_and_transliteration(self):
        # "你" ignored, "好" transliterated
        assert slugify("你，好", ignore=["你"]) == "你hao"

    def test_separator_is_empty_string(self):
        # All words joined with no separator
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_punctuation(self):
        # Separator is ".", so allowed
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_unicode(self):
        # Separator is unicode character
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_input_with_non_utf8_characters(self):
        # Should handle valid unicode input
        assert slugify("你好") == "nihao"

    def test_input_with_apostrophe(self):
        # "I'm" -> "im"
        assert slugify("I'm") == "im"

    def test_input_with_multiple_spaces_and_punctuation(self):
        assert slugify("  Hello,   world!  ") == "hello-world"