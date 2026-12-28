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
        "246": "o",       # ö
        "8217": "'",      # ’
    }

@pytest.fixture
def mock_transliteration_file(transliteration_data):
    # Patch open() for 'slugify_data.json' to return our transliteration_data
    json_data = json.dumps(transliteration_data)
    m = mock_open(read_data=json_data)
    with patch("builtins.open", m):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_transliteration_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_transliteration_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self, mock_transliteration_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self, mock_transliteration_file):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self, mock_transliteration_file):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self, mock_transliteration_file):
        assert slugify("!!!...") is None

    def test_separator_multiple_repeats(self, mock_transliteration_file):
        assert slugify("foo---bar", separator="-") == "foo-bar"

    def test_separator_custom(self, mock_transliteration_file):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self, mock_transliteration_file):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_mixed_with_ascii(self, mock_transliteration_file):
        # "你好 world" => "NiHao world" => "nihao-world"
        assert slugify("你好 world") == "nihao-world"

    def test_unicode_with_punctuation(self, mock_transliteration_file):
        # "你好，世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self, mock_transliteration_file):
        # "你好，世界", ignore=["你", "好"] => "你好 ShiJie" => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_partial_ignore(self, mock_transliteration_file):
        # "你好，世界", ignore=["你"] => "你Hao ShiJie" => "你hao-shijie"
        assert slugify("你好，世界", ignore=["你"]) == "你hao-shijie"

    def test_unicode_with_non_ascii_letters(self, mock_transliteration_file):
        # "Café" (é -> e) => "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self, mock_transliteration_file):
        # "für" (ü -> u) => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_transliterations(self, mock_transliteration_file):
        # "föö bär" (ö -> o, ä not in map, so removed) => "foo-bar"
        assert slugify("föö bär") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self, mock_transliteration_file):
        # "call me maybe", truncate=10 => "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self, mock_transliteration_file):
        # "call me maybe", truncate=1 => None (no word fits)
        assert slugify("Call me maybe", truncate=1) is None

    def test_truncate_partial_word(self, mock_transliteration_file):
        # "foo bar baz", truncate=5 => "foo"
        assert slugify("foo bar baz", truncate=5) == "foo"

    def test_truncate_with_separator(self, mock_transliteration_file):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self, mock_transliteration_file):
        # "foo bar baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self, mock_transliteration_file):
        # "你好 世界", truncate=4 => "nihao"
        assert slugify("你好 世界", truncate=4) == "nihao"

class TestSlugifyIgnore:
    def test_ignore_single_character(self, mock_transliteration_file):
        # "foo!bar", ignore=["!"] => "foo!bar"
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_ignore_multiple_characters(self, mock_transliteration_file):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_unicode_character(self, mock_transliteration_file):
        # "你好", ignore=["你"] => "你hao"
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_list_and_string_equivalence(self, mock_transliteration_file):
        # "foo!bar", ignore="!" should be same as ignore=["!"]
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_separator_character(self, mock_transliteration_file):
        # "foo-bar", ignore=["-"] => "foo-bar" (separator is preserved as is)
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self, mock_transliteration_file):
        # "!!!", ignore=["!"] => "!!!"
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_spaces(self, mock_transliteration_file):
        assert slugify("     ") is None

    def test_separator_is_space(self, mock_transliteration_file):
        # "foo bar", separator=" " => "foo bar"
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_empty_string(self, mock_transliteration_file):
        # "foo bar", separator="" => "foobar"
        assert slugify("foo bar", separator="") == "foobar"

    def test_separator_is_special_character(self, mock_transliteration_file):
        # "foo bar", separator="*" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_ignore_and_truncate(self, mock_transliteration_file):
        # "foo! bar", ignore=["!"], truncate=5 => "foo!"
        assert slugify("foo! bar", ignore=["!"], truncate=5) == "foo!"

    def test_ignore_and_unicode(self, mock_transliteration_file):
        # "你好!", ignore=["!"] => "nihao!"
        assert slugify("你好!", ignore=["!"]) == "nihao!"

    def test_truncate_removes_all(self, mock_transliteration_file):
        # "foo bar", truncate=0 => None
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_with_ignored_characters(self, mock_transliteration_file):
        # "foo! bar", ignore=["!"], truncate=4 => "foo!"
        assert slugify("foo! bar", ignore=["!"], truncate=4) == "foo!"

class TestSlugifyInputValidation:
    def test_utf8_input(self, mock_transliteration_file):
        # "Café" (é -> e) => "cafe"
        assert slugify("Café") == "cafe"

    def test_non_ascii_letters(self, mock_transliteration_file):
        # "naïve" (ï not in map, so removed) => "nave"
        assert slugify("naïve") == "nave"

    def test_apostrophe_handling(self, mock_transliteration_file):
        # "rock’n’roll" (’ in map as 8217 -> ') => "rock'n'roll"
        assert slugify("rock’n’roll") == "rock'n'roll"