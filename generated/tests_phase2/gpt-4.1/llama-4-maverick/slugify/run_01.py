# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    """
    Creates a slugify_data.json file in the working directory for the duration of the tests.
    """
    # Example transliteration data for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’
        "8211": "-",        # –
        "8212": "-",        # —
        "8216": "'",        # ‘
        "8220": '"',        # “
        "8221": '"',        # ”
        "44": ",",          # ,
        "46": ".",          # .
        "33": "!",          # !
        "63": "?",          # ?
    }
    orig_cwd = os.getcwd()
    test_dir = tmp_path_factory.mktemp("slugify_test")
    os.chdir(test_dir)
    with open("slugify_data.json", "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    yield
    os.chdir(orig_cwd)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...,,,") is None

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

    def test_truncate_exact(self):
        # "call-me-maybe" is 13, "call-me" is 7, "call-me-maybe" truncated to 10 should be "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "call-me" is 7, "call" is 4, so truncate=2 can't fit any word
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_just_fits_one_word(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_fits_two_words(self):
        # "call-me" is 7
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz" is 11, "foo-bar" is 7, "foo" is 3
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from translit data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "NiHao world" -> "nihao-world"
        assert slugify("你好 world") == "nihao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "NiHao，ShiJie" -> "nihao-shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accents(self):
        # "Café" -> "Cafe" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" -> "fur" (ü -> u)
        assert slugify("für") == "fur"

    def test_unicode_with_dashlike_punctuation(self):
        # "foo–bar—baz" (en dash, em dash) -> "foo-bar-baz"
        assert slugify("foo–bar—baz") == "foo-bar-baz"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # Ignore "你", so it is preserved, "好" is transliterated
        assert slugify("你好", ignore="你") == "你hao"

    def test_ignore_list_of_chars(self):
        # Ignore both "你" and "好"
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_ignore_with_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_with_unicode_and_ascii(self):
        # Ignore "你" and "世"
        assert slugify("你好，世界", ignore=["你", "世"]) == "你hao-shijie"

    def test_ignore_with_separator_in_ignore(self):
        # Ignore "-" (the separator), so it is preserved
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_with_multiple_occurrences(self):
        # Ignore "o", so all "o" are preserved
        assert slugify("foo boo zoo", ignore="o") == "fo-o-bo-o-zo-o"

    def test_ignore_with_truncate(self):
        # "foo,bar,baz", ignore ","; truncate=7, so "foo,bar"
        assert slugify("foo,bar,baz", ignore=",", truncate=7) == "foo,bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # All input is ignored, so output is the ignored char(s)
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_separator(self):
        # Input is "--", ignore "-", separator is "-"
        assert slugify("--", ignore="-") == "--"

    def test_separator_only_output(self):
        # Input is " - ", after cleanup only separator remains
        assert slugify(" - ") is None

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1, can't fit any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_removes_some_words(self):
        # "foo bar baz", truncate=4, only "foo" fits
        assert slugify("foo bar baz", truncate=4) == "foo"

    def test_ignore_and_truncate_combined(self):
        # "你好，世界", ignore "你", truncate=6
        # "你hao-shijie" -> "你hao"
        assert slugify("你好，世界", ignore="你", truncate=6) == "你hao"

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # Should handle valid UTF-8 input
        assert slugify("Café 你好") == "cafe-nihao"

    def test_non_ascii_separator(self):
        # Separator is "_", should work
        assert slugify("foo bar", separator="_") == "foo_bar"

    def test_separator_is_space(self):
        # Separator is space, should join with spaces
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_ignore_is_list(self):
        # Ignore as list of chars
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_is_string(self):
        # Ignore as string of chars
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_is_multiple_chars_string(self):
        # Ignore as string of multiple chars
        assert slugify("foo,bar:baz", ignore=",:") == "foo,bar:baz"