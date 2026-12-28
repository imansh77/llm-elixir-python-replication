# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for testing
    return {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",
        "246": "o",
        "8217": "'",
    }

@pytest.fixture(autouse=True)
def mock_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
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

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_leading_trailing_separator(self):
        assert slugify("  foo bar  ") == "foo-bar"

    def test_ascii_repeated_separator(self):
        assert slugify("foo    bar") == "foo-bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ascii(self):
        # "Hello 你好" => "Hello NiHao" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (comma is not in ignore, so removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_punctuation(self):
        # ignore comma, so "你好，世界" => "nihao,shijie"
        assert slugify("你好，世界", ignore=["，"]) == "nihao,shijie"

    def test_unicode_with_multiple_ignored(self):
        # ignore ["你", "，"], so "你好，世界" => "你hao,shijie"
        assert slugify("你好，世界", ignore=["你", "，"]) == "你hao,shijie"

    def test_unicode_with_non_transliterated(self):
        # "abc Ω" (Omega not in transliteration_data) => "abc"
        assert slugify("abc Ω") == "abc"

    def test_unicode_with_accented(self):
        # "Café" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" (ü -> u)
        assert slugify("für") == "fur"

    def test_unicode_with_umlaut_and_separator(self):
        # "föö bar" (ö -> o)
        assert slugify("föö bar") == "foo-bar"

class TestSlugifyOptions:
    def test_custom_separator(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_empty_separator(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_lowercase_false(self):
        assert slugify("Foo Bar", lowercase=False) == "Foo-Bar"

    def test_truncate_removes_last_word(self):
        # "foo bar baz", truncate=7, should be "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3, should be "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        assert slugify("foo bar", truncate=1) is None

    def test_ignore_single_char(self):
        # ignore "o", so "foo bar" => "fo-o-bar"
        assert slugify("foo bar", ignore=["o"]) == "fo-o-bar"

    def test_ignore_multiple_chars(self):
        # ignore "o" and "a", so "foo bar" => "fo-o-b-a-r"
        assert slugify("foo bar", ignore=["o", "a"]) == "fo-o-b-a-r"

    def test_ignore_string(self):
        # ignore "o", passed as string
        assert slugify("foo bar", ignore="o") == "fo-o-bar"

    def test_ignore_punctuation(self):
        # ignore apostrophe
        assert slugify("I'm here", ignore=["'"]) == "im-here"

    def test_ignore_unicode_punctuation(self):
        # ignore unicode apostrophe (8217)
        assert slugify("I’m here", ignore=["’"]) == "im-here"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # All input is ignored, so slug is just those chars
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_spaces(self):
        # Only ignored chars and spaces, should preserve ignored
        assert slugify("! ! !", ignore=["!"]) == "!!!"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_ignored(self):
        # "foo bar", ignore "o", truncate=5: "fo-o"
        assert slugify("foo bar", ignore=["o"], truncate=5) == "fo-o"

    def test_separator_long_string(self):
        # Custom separator longer than 1 char
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_and_truncate(self):
        # "foo bar baz", separator="_", truncate=7: "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_unicode_and_ascii_mix(self):
        # "你好 foo" => "nihao-foo"
        assert slugify("你好 foo") == "nihao-foo"

    def test_unicode_and_ascii_mix_truncate(self):
        # "你好 foo bar", truncate=8: "nihao-foo"
        assert slugify("你好 foo bar", truncate=8) == "nihao-foo"

    def test_unicode_and_ascii_mix_truncate_small(self):
        # "你好 foo bar", truncate=5: "nihao"
        assert slugify("你好 foo bar", truncate=5) == "nihao"

    def test_unicode_and_ascii_mix_truncate_none_fit(self):
        # "你好 foo bar", truncate=2: None
        assert slugify("你好 foo bar", truncate=2) is None