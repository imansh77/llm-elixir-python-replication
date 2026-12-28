# test_slugify.py

import pytest
import json
import builtins
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for test coverage
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’
    }

@pytest.fixture(autouse=True)
def patch_transliteration_data(transliteration_data):
    # Patch the open function to return our transliteration_data as JSON
    m = mock_open(read_data=json.dumps(transliteration_data))
    with patch("builtins.open", m):
        # Patch the module-level TRANSLITERATION_DATA
        with patch("implementation.TRANSLITERATION_DATA", transliteration_data):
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

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_whitespace(self):
        assert slugify("     ") is None

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from transliteration_data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_string(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shijie"

    def test_unicode_with_punctuation_and_ignore(self):
        # "你好，世界！", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界！", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_accents(self):
        # "Café" => "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_apostrophe(self):
        # "L’été d’Adam" => "lete-dadam"
        assert slugify("L’été d’Adam") == "lete-dadam"

    def test_unicode_with_custom_separator(self):
        # "你好 世界" => "nihao_shijie"
        assert slugify("你好 世界", separator="_") == "nihao_shijie"

    def test_unicode_truncate(self):
        # "你好 世界" => "nihao-shijie", truncate=7 => "nihao"
        assert slugify("你好 世界", truncate=7) == "nihao"

    def test_unicode_truncate_too_small(self):
        # "你好 世界" => "nihao-shijie", truncate=2 => None
        assert slugify("你好 世界", truncate=2) is None

class TestSlugifyIgnore:
    def test_ignore_ascii_punctuation(self):
        # Ignore comma
        assert slugify("Hello, World!", ignore=",") == "hello,-world"

    def test_ignore_multiple_ascii(self):
        # Ignore comma and exclamation
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

    def test_ignore_unicode_and_ascii(self):
        # Ignore "你" and comma
        assert slugify("你好, 世界", ignore=["你", ","]) == "你hao,-shijie"

    def test_ignore_separator_character(self):
        # Ignore the separator character itself
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_word(self):
        # Ignore a whole word (should preserve as is)
        assert slugify("foo bar", ignore="foo") == "foo-bar"

class TestSlugifySeparator:
    def test_separator_multiple_characters(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_punctuation(self):
        # Separator is a punctuation character (should be allowed)
        assert slugify("foo bar baz", separator=".") == "foo.bar.baz"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All characters are ignored, so slug is just the original string
        assert slugify("!!!", ignore=["!", ",", "."]) == "!!!"

    def test_all_ignored_and_lowercase_false(self):
        assert slugify("FOO", ignore="FOO", lowercase=False) == "FOO"

    def test_truncate_exact_word_boundary(self):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_length(self):
        # "foo bar baz", separator="__", truncate=9 => "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=9) == "foo__bar"

    def test_truncate_with_no_words_fitting(self):
        # "foo bar", truncate=1 => None
        assert slugify("foo bar", truncate=1) is None

    def test_separator_only_slug(self):
        # Input is only separator characters
        assert slugify("---", separator="-") is None

    def test_slug_with_numbers(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_slug_with_mixed_alphanum(self):
        assert slugify("foo123 bar456") == "foo123-bar456"

    def test_slug_with_leading_separator(self):
        # Input with leading separator
        assert slugify("-foo bar-") == "foo-bar"

    def test_slug_with_trailing_separator(self):
        # Input with trailing separator
        assert slugify("foo bar-") == "foo-bar"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should not raise, as Python 3 str is always Unicode
        assert slugify("abc") == "abc"

    def test_ignore_is_none(self):
        assert slugify("foo bar", ignore=None) == "foo-bar"

    def test_ignore_is_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_is_empty_string(self):
        assert slugify("foo bar", ignore="") == "foo-bar"