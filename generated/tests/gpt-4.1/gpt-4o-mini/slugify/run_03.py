# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for common test cases
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "ma",      # 吗
        "8217": "'",        # ’ (right single quote)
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

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == None

    def test_ascii_truncate_one_word_fits(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_separators(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 => NiHao
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # 你好 => Ni-Hao
        assert slugify("你好", separator="-") == "ni-hao"

    def test_unicode_mixed_ascii_unicode(self):
        # "Hello 你好" => "hello-ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_punctuation(self):
        # "你好，世界", ignore=["，"] => "ni-hao，shi-jie"
        assert slugify("你好，世界", ignore=["，"]) == "ni-hao，shi-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "你好x" => "nihaox"
        assert slugify("你好x") == "nihaox"

    def test_unicode_with_accented(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_ignored(self):
        # "你好，世界", ignore=["你", "，"] => "你好-hao-shi-jie"
        assert slugify("你好，世界", ignore=["你", "，"]) == "你好-hao-shi-jie"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # All input is ignored, should return the ignored chars joined by separator
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_ignored_and_non_ignored_mix(self):
        # "a!b!c", ignore=["!"] => "a!b!c"
        assert slugify("a!b!c", ignore=["!"]) == "a!b!c"

    def test_ignored_unicode_characters(self):
        # "你好", ignore=["你"] => "你hao"
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_truncate_with_ignored(self):
        # "你好 世界", ignore=["你"], truncate=4 => "你hao"
        assert slugify("你好 世界", ignore=["你"], truncate=4) == "你hao"

    def test_truncate_with_separator(self):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_and_ignored(self):
        # "foo! bar! baz!", ignore=["!"], truncate=8 => "foo!-bar!"
        assert slugify("foo! bar! baz!", ignore=["!"], truncate=8) == "foo!-bar!"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        assert slugify("foo bar", truncate=-1) is None

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_is_empty_string(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should not raise, as Python 3 str is always Unicode
        assert slugify("abc") == "abc"

    def test_ignore_as_string(self):
        # ignore="!" should preserve all "!" characters
        assert slugify("a!b!c", ignore="!") == "a!b!c"

    def test_ignore_as_list(self):
        # ignore=["!"] should preserve all "!" characters
        assert slugify("a!b!c", ignore=["!"]) == "a!b!c"

    def test_ignore_empty_list(self):
        assert slugify("a!b!c", ignore=[]) == "abc"

    def test_ignore_empty_string(self):
        assert slugify("a!b!c", ignore="") == "abc"

    def test_separator_is_digit(self):
        assert slugify("foo bar", separator="1") == "foo1bar"

    def test_separator_is_special_char(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

class TestSlugifyPunctuationAndWhitespace:
    def test_multiple_punctuation(self):
        assert slugify("foo!!! bar??? baz...") == "foo-bar-baz"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_mixed_whitespace(self):
        assert slugify("foo \t  bar \n baz") == "foo-bar-baz"

    def test_leading_trailing_punctuation(self):
        assert slugify("!!!foo bar!!!") == "foo-bar"

    def test_internal_punctuation(self):
        assert slugify("foo,bar;baz") == "foo-bar-baz"

    def test_apostrophe_handling(self):
        # "I'm" => "im"
        assert slugify("I'm") == "im"

    def test_unicode_apostrophe(self):
        # "I’m" (U+2019) => "im"
        assert slugify("I’m") == "im"

class TestSlugifyReturnType:
    def test_return_type_str(self):
        result = slugify("foo bar")
        assert isinstance(result, str)

    def test_return_type_none(self):
        assert slugify("!!!") is None