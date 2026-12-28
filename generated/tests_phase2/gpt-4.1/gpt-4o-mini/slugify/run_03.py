# test_slugify.py

import pytest
import json
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for common test cases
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
    # Patch open() to return the transliteration_data as JSON
    data_json = json.dumps(transliteration_data)
    with patch("builtins.open", mock_open(read_data=data_json)):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_transliteration_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_transliteration_file):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self, mock_transliteration_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self, mock_transliteration_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self, mock_transliteration_file):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self, mock_transliteration_file):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self, mock_transliteration_file):
        assert slugify("") is None

    def test_punctuation_only(self, mock_transliteration_file):
        assert slugify("!@#$%^&*()") is None

    def test_alphanumeric_and_underscore(self, mock_transliteration_file):
        assert slugify("foo_bar") == "foo_bar"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self, mock_transliteration_file):
        # "你好" => "NiHao" -> "nihao"
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self, mock_transliteration_file):
        # "你好 世界" => "NiHao ShiJie" -> "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ascii(self, mock_transliteration_file):
        # "Hello 你好" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_punctuation(self, mock_transliteration_file):
        # "你好，世界" => "nihao-shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accent(self, mock_transliteration_file):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self, mock_transliteration_file):
        # "für" => "fur"
        assert slugify("für") == "fur"

class TestSlugifyIgnore:
    def test_ignore_single_character(self, mock_transliteration_file):
        # Ignore "你", so it stays as "你", "好" transliterates to "Hao"
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_multiple_characters(self, mock_transliteration_file):
        # Ignore "你" and "好", both preserved
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_ignore_unicode_and_ascii(self, mock_transliteration_file):
        # Ignore "你", "好", and "!" (punctuation)
        assert slugify("你好! world!", ignore=["你", "好", "!"]) == "你好-world!"

    def test_ignore_punctuation(self, mock_transliteration_file):
        # Ignore "!", so it is preserved
        assert slugify("Hello!", ignore=["!"]) == "hello!"

    def test_ignore_list_and_str_equivalence(self, mock_transliteration_file):
        # ignore="你" (str) should be treated as a list of one char
        assert slugify("你好", ignore="你") == "你hao"

class TestSlugifyTruncate:
    def test_truncate_exact(self, mock_transliteration_file):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self, mock_transliteration_file):
        # "call-me-maybe" truncated to 4: "call"
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self, mock_transliteration_file):
        # "call-me-maybe" truncated to 2: no word fits
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_with_unicode(self, mock_transliteration_file):
        # "你好 世界" => "nihao-shijie", truncate=5: "nihao"
        assert slugify("你好 世界", truncate=5) == "nihao"

    def test_truncate_with_separator_length(self, mock_transliteration_file):
        # "foo bar baz" => "foo-bar-baz", truncate=7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self, mock_transliteration_file):
        # "foo bar baz" => "foo_bar_baz", truncate=7: "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self, mock_transliteration_file):
        # Only ignored chars, should return them as is
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_whitespace(self, mock_transliteration_file):
        # Only ignored chars and whitespace, should return ignored chars
        assert slugify(" ! ! ", ignore=["!"]) == "!!"

    def test_separator_is_space(self, mock_transliteration_file):
        # Separator is space, so words are separated by space
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_multi_char(self, mock_transliteration_file):
        # Separator is "--"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_ignore_separator_character(self, mock_transliteration_file):
        # If separator is "_" and "_" is ignored, ignored char is preserved
        assert slugify("foo_bar", separator="_", ignore=["_"]) == "foo_bar"

    def test_truncate_removes_all_but_ignored(self, mock_transliteration_file):
        # Only ignored chars fit in truncate
        assert slugify("!!!", ignore=["!"], truncate=2) == "!!"

    def test_truncate_with_ignored_and_normal(self, mock_transliteration_file):
        # "foo! bar" with ignore "!" and truncate=5: "foo!"
        assert slugify("foo! bar", ignore=["!"], truncate=5) == "foo!"

class TestSlugifyInputValidation:
    def test_utf8_input(self, mock_transliteration_file):
        # Input with valid UTF-8
        assert slugify("Café 你好") == "cafe-nihao"

    def test_non_ascii_with_no_transliteration(self, mock_transliteration_file):
        # Character not in transliteration_data, not alnum, not ignored
        # Should be removed
        assert slugify("foo\u2603bar") == "foobar"  # \u2603 = snowman

    def test_alphanumeric_with_dash(self, mock_transliteration_file):
        # Dash is not alnum, so removed unless separator
        assert slugify("foo-bar") == "foo-bar"

    def test_alphanumeric_with_underscore(self, mock_transliteration_file):
        # Underscore is considered a word char
        assert slugify("foo_bar") == "foo_bar"