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
    }

@pytest.fixture
def mock_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self, mock_load_transliteration_data):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, mock_load_transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self, mock_load_transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self, mock_load_transliteration_data):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self, mock_load_transliteration_data):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self, mock_load_transliteration_data):
        assert slugify("") is None

    def test_punctuation_only(self, mock_load_transliteration_data):
        assert slugify("!!!...") is None

    def test_separator_multi_char(self, mock_load_transliteration_data):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_latin(self, mock_load_transliteration_data):
        # é -> e, ü -> u, ö -> o, ñ -> n
        assert slugify("Café für señor") == "cafe-fur-senor"

    def test_unicode_chinese(self, mock_load_transliteration_data):
        # 你 (20320): Ni, 好 (22909): Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_chinese_with_ignored(self, mock_load_transliteration_data):
        # Ignore 你 and 好, transliterate others
        assert slugify("你好世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_mixed(self, mock_load_transliteration_data):
        # "你好, world!" -> "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation_and_ignore(self, mock_load_transliteration_data):
        # Ignore comma, keep it in output
        assert slugify("你好, 世界", ignore=[","]) == "ni-hao,-shi-jie"

class TestSlugifyTruncate:
    def test_truncate_exact(self, mock_load_transliteration_data):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self, mock_load_transliteration_data):
        # "foo bar baz" truncated to 3: "foo"
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_too_small(self, mock_load_transliteration_data):
        # No word fits in 1 char
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_word_boundary(self, mock_load_transliteration_data):
        # "foo-bar-baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self, mock_load_transliteration_data):
        # "foo__bar__baz" truncated to 8: "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

class TestSlugifyIgnore:
    def test_ignore_single_char(self, mock_load_transliteration_data):
        # Ignore "!"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

    def test_ignore_multiple_chars(self, mock_load_transliteration_data):
        # Ignore "!", ","
        assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

    def test_ignore_unicode_char(self, mock_load_transliteration_data):
        # Ignore "é"
        assert slugify("Café", ignore=["é"]) == "caf-é"

    def test_ignore_list_and_str_equivalence(self, mock_load_transliteration_data):
        # ignore as string
        assert slugify("foo!bar", ignore="!") == "foo!bar"
        # ignore as list
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_ignore_separator_char(self, mock_load_transliteration_data):
        # Ignore "-" so it is not removed
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self, mock_load_transliteration_data):
        # Only ignored chars, should return them
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_spaces(self, mock_load_transliteration_data):
        assert slugify("     ") is None

    def test_separator_is_space(self, mock_load_transliteration_data):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_empty_string(self, mock_load_transliteration_data):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_ignore_and_truncate(self, mock_load_transliteration_data):
        # "foo! bar" with ignore "!" and truncate=5: "foo!"
        assert slugify("foo! bar", ignore=["!"], truncate=5) == "foo!"

    def test_ignore_removes_all_but_ignored(self, mock_load_transliteration_data):
        # Only ignored chars remain, but not alphanumerics
        assert slugify("!!!", ignore=["!"], truncate=1) == "!"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self, mock_load_transliteration_data):
        # Should not raise, as Python 3 str is always Unicode
        assert slugify("abc") == "abc"

    def test_none_input(self, mock_load_transliteration_data):
        with pytest.raises(TypeError):
            slugify(None)

    def test_numeric_input(self, mock_load_transliteration_data):
        # Should treat as string
        assert slugify(str(12345)) == "12345"

    def test_ignore_is_none(self, mock_load_transliteration_data):
        # Should not fail if ignore is None
        assert slugify("foo!bar", ignore=None) == "foobar"

    def test_ignore_is_empty_list(self, mock_load_transliteration_data):
        assert slugify("foo!bar", ignore=[]) == "foobar"