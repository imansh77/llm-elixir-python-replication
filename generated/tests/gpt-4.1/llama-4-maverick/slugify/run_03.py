# test_slugify.py

import json
import os
import pytest
from unittest import mock

import implementation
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
        "8217": "'",        # ’
    }
    file_path = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch the open function in implementation to use this file
    with mock.patch("implementation.open", mock.mock_open(read_data=json.dumps(data)), create=True):
        # Force reload of transliteration data for the test session
        implementation.TRANSLITERATION_DATA = implementation.load_transliteration_data()
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> NiHao
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # 你好，世界 (20320, 22909, 65292, 19990, 30028)
        # 65292 is '，' (Chinese comma), not in transliteration data, so removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore 你 and 好
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_transliteration_with_ignore_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你hao-shijie"

    def test_unicode_with_accented_characters(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü (252) -> u
        assert slugify("für") == "fur"

    def test_unicode_with_apostrophe(self):
        # ’ (8217) -> '
        assert slugify("rock’n’roll") == "rocknroll"

    def test_unicode_with_mixed_ascii_and_unicode(self):
        assert slugify("Hello 你好 World") == "hello-nihao-world"

    def test_unicode_with_punctuation_and_ignore(self):
        # Ignore comma
        assert slugify("你好，世界", ignore="，") == "nihao，shijie"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_multiple_chars(self):
        assert slugify("foo,bar.baz", ignore=[",", "."]) == "foo,bar.baz"

    def test_ignore_with_separator(self):
        assert slugify("foo, bar", ignore=",") == "foo,bar"

    def test_ignore_with_truncate(self):
        # Truncate should count ignored chars as part of length
        assert slugify("foo, bar", ignore=",", truncate=5) == "foo,"

    def test_ignore_with_non_ascii(self):
        # Ignore '你'
        assert slugify("你好", ignore="你") == "你hao"

    def test_ignore_with_separator_and_non_ascii(self):
        assert slugify("你好 世界", ignore="你", separator="_") == "你hao_shijie"

class TestSlugifySeparator:
    def test_separator_dash(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_special_char(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_multi_char(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_with_truncate(self):
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

class TestSlugifyTruncate:
    def test_truncate_none(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_truncate_shorter_than_first_word(self):
        assert slugify("foobar baz", truncate=2) is None

    def test_truncate_exact_first_word(self):
        assert slugify("foobar baz", truncate=6) == "foobar"

    def test_truncate_between_words(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_exact_two_words(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_length(self):
        # "foo-bar" is 7, "foo-bar-baz" is 11
        assert slugify("foo bar baz", truncate=11) == "foo-bar-baz"

    def test_truncate_with_ignore(self):
        # "foo,bar" is 7, with ignore=","
        assert slugify("foo,bar baz", ignore=",", truncate=7) == "foo,bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        assert slugify(",,,", ignore=",") == ",,,"

    def test_only_ignored_chars_and_spaces(self):
        assert slugify(" , , ", ignore=",") == ",,"

    def test_only_ignored_chars_and_punctuation(self):
        assert slugify(",,.!?", ignore=",") == ",,"

    def test_only_spaces_and_punctuation(self):
        assert slugify("   !!!   ") is None

    def test_separator_is_ignored_char(self):
        # Separator is also in ignore, should still work
        assert slugify("foo, bar", separator=",", ignore=",") == "foo,bar"

    def test_separator_is_non_alnum(self):
        # Separator is a non-alphanumeric char not in ignore
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_and_ignore_overlap(self):
        # Both separator and ignore are "-"
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        # No word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_separator(self):
        # "foo-bar" is 7, "foo" is 3, "bar" is 3, separator is 1
        assert slugify("foo bar", truncate=4) == "foo"

    def test_truncate_with_ignored_separator(self):
        # Separator is ignored char
        assert slugify("foo-bar", separator="-", ignore="-", truncate=7) == "foo-bar"