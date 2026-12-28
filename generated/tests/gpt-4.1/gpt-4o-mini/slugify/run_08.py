# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for common test cases
    return {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",
        "246": "o",
        "241": "n",
        "8217": "'",  # right single quote
        "8216": "'",  # left single quote
    }

@pytest.fixture(autouse=True)
def mock_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_separator_and_lowercase(self):
        assert slugify("Foo Bar", separator=".", lowercase=True) == "foo.bar"

    def test_separator_strip(self):
        assert slugify("  foo  ", separator="_") == "foo"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_latin(self):
        # é -> e, ü -> u, ö -> o, ñ -> n
        assert slugify("Café für señor") == "cafe-fur-senor"

    def test_unicode_mixed(self):
        # "你好，世界" => "ni-hao-shi-jie"
        # 你: 20320, 好: 22909, 世: 19990, 界: 30028
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_ignore(self):
        # ignore ["你"], so "你好，世界" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated(self):
        # If a character is not in transliteration_data and not alnum, it's removed
        assert slugify("你好🙂世界") == "ni-hao-shi-jie"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "foo-bar-baz" truncated to 3: only "foo" fits
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_too_small(self):
        # "foo-bar" truncated to 1: no word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_word_boundary(self):
        # "foo-bar-baz" truncated to 7: "foo-bar" (3+3+1)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz" truncated to 6: only "foo" fits (3+1+3 > 6)
        assert slugify("foo bar baz", truncate=6) == "foo"

    def test_truncate_with_unicode(self):
        # "ni-hao-shi-jie" truncated to 5: only "ni-hao" (2+1+3=6 > 5, so only "ni" fits)
        assert slugify("你好，世界", truncate=5) == "ni"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # ignore comma
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_multiple_chars(self):
        # ignore comma and exclamation
        assert slugify("foo, bar! baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_unicode_char(self):
        # ignore "é"
        assert slugify("Café", ignore=["é"]) == "Café"

    def test_ignore_and_separator(self):
        # ignore comma, use underscore
        assert slugify("foo, bar, baz", ignore=[","], separator="_") == "foo,bar,baz"

    def test_ignore_and_truncate(self):
        # ignore comma, truncate to 7: "foo,bar"
        assert slugify("foo, bar, baz", ignore=[","], truncate=7) == "foo,bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # input is only ignored chars, should return them
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_whitespace(self):
        # input is only ignored chars and whitespace, should return ignored chars
        assert slugify(" ! ! ", ignore=["!"]) == "!!"

    def test_ignore_empty_list(self):
        # ignore is empty, behaves as normal
        assert slugify("foo, bar") == "foo-bar"

    def test_ignore_string(self):
        # ignore as string, not list
        assert slugify("foo, bar", ignore=",") == "foo,bar"

    def test_separator_empty(self):
        # separator is empty string, words are joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_special_char(self):
        # separator is a special char
        assert slugify("foo bar baz", separator="*") == "foo*bar*baz"

    def test_unicode_normalization(self):
        # "e\u0301" (e + combining acute) should be normalized to "e"
        assert slugify("Cafe\u0301") == "cafe"

    def test_apostrophe_handling(self):
        # right single quote (8217) mapped to "'"
        assert slugify("L’amour") == "lamour"

    def test_apostrophe_ignored(self):
        # right single quote (8217) ignored
        assert slugify("L’amour", ignore=["’"]) == "l’amour"

    def test_input_with_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_all_spaces(self):
        assert slugify("     ") is None

    def test_input_all_ignored_and_spaces(self):
        assert slugify("  !!  ", ignore=["!"]) == "!!"

    def test_input_with_mixed_case_and_unicode(self):
        # "Café Für Señor" -> "cafe-fur-senor"
        assert slugify("Café Für Señor") == "cafe-fur-senor"

    def test_input_with_dash_separator_and_truncate(self):
        # "foo bar baz" -> "foo-bar-baz", truncate=7 -> "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"