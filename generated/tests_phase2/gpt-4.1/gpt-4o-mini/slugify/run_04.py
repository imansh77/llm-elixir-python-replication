# test_slugify.py

import pytest
import json
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for test coverage
    return {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
    }

@pytest.fixture
def mock_transliteration_file(transliteration_data):
    # Patch open() and json.load() to return transliteration_data
    data_json = json.dumps(transliteration_data)
    with patch("builtins.open", mock_open(read_data=data_json)):
        with patch("json.load", return_value=transliteration_data):
            yield

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_transliteration_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_transliteration_file):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self, mock_transliteration_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self, mock_transliteration_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self, mock_transliteration_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self, mock_transliteration_file):
        # "call" is 4, "me" is 2, "maybe" is 5; truncate=2 can't fit any word
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact_word(self, mock_transliteration_file):
        # "call" is 4, fits exactly
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_partial_word(self, mock_transliteration_file):
        # "call" is 4, "me" is 2, "maybe" is 5; truncate=6 fits "call-me"
        assert slugify("Call me maybe", truncate=6) == "call-me"

    def test_ascii_truncate_with_separator(self, mock_transliteration_file):
        # "call" is 4, "me" is 2, "maybe" is 5; separator adds 1
        # "call-me" is 4+1+2=7, fits in truncate=7
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_truncate_with_no_words(self, mock_transliteration_file):
        assert slugify("   ", truncate=1) is None

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_transliteration_file):
        # "你好" => "NiHao" (from transliteration_data), default lowercase and separator
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self, mock_transliteration_file):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self, mock_transliteration_file):
        # "你好，世界", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_partial_ignore(self, mock_transliteration_file):
        # "你好，世界", ignore ["你"] => "你hao-shijie"
        assert slugify("你好，世界", ignore=["你"]) == "你hao-shijie"

    def test_unicode_with_non_transliterated_char(self, mock_transliteration_file):
        # "ü" (codepoint 252) => "u"
        assert slugify("für") == "fur"

    def test_unicode_with_combining_marks(self, mock_transliteration_file):
        # "é" (codepoint 233) => "e"
        assert slugify("Café") == "cafe"

    def test_unicode_with_mixed_ascii(self, mock_transliteration_file):
        # "你好, friend!" => "nihao-friend"
        assert slugify("你好, friend!") == "nihao-friend"

class TestSlugifyWhitespaceAndPunctuation:
    def test_leading_trailing_whitespace(self, mock_transliteration_file):
        assert slugify("   foo bar   ") == "foo-bar"

    def test_repeated_whitespace(self, mock_transliteration_file):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_only_punctuation(self, mock_transliteration_file):
        assert slugify("!!!") is None

    def test_empty_string(self, mock_transliteration_file):
        assert slugify("") is None

    def test_whitespace_only(self, mock_transliteration_file):
        assert slugify("    ") is None

    def test_separator_in_input(self, mock_transliteration_file):
        # Input contains separator, but only output separator is allowed
        assert slugify("foo-bar baz") == "foo-bar-baz"

    def test_custom_separator_multiple_chars(self, mock_transliteration_file):
        assert slugify("foo bar", separator="__") == "foo__bar"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self, mock_transliteration_file):
        # Ignore "!" so it is preserved
        assert slugify("Hello!", ignore="!") == "hello!"

    def test_ignore_list_of_chars(self, mock_transliteration_file):
        # Ignore "!" and "?" so both are preserved
        assert slugify("Hello! Who?", ignore=["!", "?"]) == "hello!-who?"

    def test_ignore_unicode_char(self, mock_transliteration_file):
        # Ignore "你", so it is preserved, "好" transliterated
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_separator_char(self, mock_transliteration_file):
        # Ignore "-" so it is preserved in output
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_space(self, mock_transliteration_file):
        # Ignore space, so spaces are not replaced by separator
        assert slugify("foo bar", ignore=" ") == "foo bar"

class TestSlugifyEdgeCases:
    def test_truncate_removes_all(self, mock_transliteration_file):
        # "foo" is 3, truncate=2, nothing fits
        assert slugify("foo", truncate=2) is None

    def test_truncate_exact_fit(self, mock_transliteration_file):
        # "foo" is 3, truncate=3, fits exactly
        assert slugify("foo", truncate=3) == "foo"

    def test_truncate_with_separator_and_ignore(self, mock_transliteration_file):
        # "foo! bar?" with ignore "!" and "?", truncate=7
        # "foo!" is 4, "bar?" is 4, separator is 1
        # Only "foo!" fits
        assert slugify("foo! bar?", ignore=["!", "?"], truncate=4) == "foo!"

    def test_separator_is_alphanumeric(self, mock_transliteration_file):
        # Separator is "x", which is alphanumeric, allowed
        assert slugify("foo bar", separator="x") == "fooxbar"

    def test_separator_is_unicode(self, mock_transliteration_file):
        # Separator is "ü", which is not alphanumeric, but allowed as per spec
        assert slugify("foo bar", separator="ü") == "fooübar"

    def test_ignore_overrides_punctuation_removal(self, mock_transliteration_file):
        # Ignore "," so it is preserved
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_and_separator_overlap(self, mock_transliteration_file):
        # Ignore "-" and use "-" as separator
        assert slugify("foo-bar baz", ignore=["-"]) == "foo-bar-baz"