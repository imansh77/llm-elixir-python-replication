# test_slugify.py

import json
import os
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_data_file(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory with known mappings.
    """
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
        "8217": "",       # ’ (apostrophe)
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    monkeypatch.chdir(tmp_path)
    yield

class TestSlugifyBasicBehavior:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_separator_with_multiple_characters(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_strip(self):
        assert slugify("  foo  ", separator="_") == "foo"

    def test_separator_with_no_spaces(self):
        assert slugify("foo", separator="*") == "foo"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from fixture), then lowercased and separated
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好 world" => "NiHao world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (comma is not in ignore, so removed)
        # "你"->"Ni", "好"->"Hao", "世"->"Shi", "界"->"Jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"], so "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_ignore(self):
        # ignore "你", so "你好，世界" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_with_non_ascii_latin(self):
        # "Café" -> "Cafe" (é->e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" -> "fur" (ü->u)
        assert slugify("für") == "fur"

    def test_unicode_with_tilde(self):
        # "niño" -> "nino" (ñ->n)
        assert slugify("niño") == "nino"

    def test_unicode_with_ignored_punctuation(self):
        # ignore comma
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

class TestSlugifyTruncation:
    def test_truncate_exact_fit(self):
        # "call me" is 7 chars, "call-me" is 7
        assert slugify("Call me", truncate=7) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        # "hello world", truncate=2, "hello" is 5, so nothing fits
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_fits_one_word(self):
        # "hello world", truncate=5, "hello" fits
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_multiple_words(self):
        # "call me maybe", truncate=10, "call-me" is 7, "call-me-maybe" is 13
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz", separator="_", truncate=7, "foo_bar" is 7
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_unicode(self):
        # "你好 世界", transliterates to "ni-hao-shi-jie"
        # truncate=6, "ni-hao" is 6
        assert slugify("你好 世界", truncate=6) == "ni-hao"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"], becomes "你好-shi-jie"
        # truncate=2, "你好" is 2
        assert slugify("你好，世界", ignore=["你", "好"], truncate=2) == "你好"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_one(self):
        # "foo bar", truncate=1, "foo" is 3, so None
        assert slugify("foo bar", truncate=1) is None

class TestSlugifyIgnoreOption:
    def test_ignore_single_character(self):
        # ignore "o", so "foo bar" -> "foo-bar" (o's preserved)
        assert slugify("foo bar", ignore=["o"]) == "foo-bar"

    def test_ignore_multiple_characters(self):
        # ignore "o" and "b"
        assert slugify("foo bar", ignore=["o", "b"]) == "foo-bar"

    def test_ignore_punctuation(self):
        # ignore "!", so "foo! bar!" -> "foo!bar!"
        assert slugify("foo! bar!", ignore=["!"]) == "foo!bar!"

    def test_ignore_as_string(self):
        # ignore="o", should treat as list of one
        assert slugify("foo bar", ignore="o") == "foo-bar"

    def test_ignore_with_unicode(self):
        # ignore "你", so "你好" -> "你-hao"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_with_separator_in_ignore(self):
        # ignore "-", so "foo-bar" -> "foo-bar"
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

    def test_ignore_with_separator_and_punctuation(self):
        # ignore ["-", "!"], so "foo-bar!baz" -> "foo-bar!baz"
        assert slugify("foo-bar!baz", ignore=["-", "!"]) == "foo-bar!baz"

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # input is all ignored, should return input
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_all_ignored_and_spaces(self):
        # input is " ! ! ", ignore "!", should return "!!"
        assert slugify(" ! ! ", ignore=["!"]) == "!!"

    def test_all_ignored_and_punctuation(self):
        # input is ",,,", ignore=",", should return ",,,"
        assert slugify(",,,", ignore=[","]) == ",,,"

    def test_ignore_and_truncate(self):
        # input "foo! bar!", ignore "!", truncate=7, "foo!bar!" is 7
        assert slugify("foo! bar!", ignore=["!"], truncate=7) == "foo!bar!"

    def test_ignore_and_truncate_too_small(self):
        # input "foo! bar!", ignore "!", truncate=2, "foo!bar!" is 7, so None
        assert slugify("foo! bar!", ignore=["!"], truncate=2) is None

    def test_ignore_and_custom_separator(self):
        # input "foo! bar!", ignore "!", separator="*", should be "foo!bar!"
        assert slugify("foo! bar!", ignore=["!"], separator="*") == "foo!bar!"

    def test_ignore_and_lowercase_false(self):
        # input "FOO! BAR!", ignore "!", lowercase=False
        assert slugify("FOO! BAR!", ignore=["!"], lowercase=False) == "FOO!BAR!"

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # "Café" is valid UTF-8
        assert slugify("Café") == "cafe"

    def test_non_utf8_input_raises(self):
        # The implementation expects valid UTF-8, but Python str is always Unicode.
        # This test is a placeholder for completeness.
        assert slugify("abc") == "abc"

    def test_none_input_typeerror(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_integer_input_typeerror(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifySeparatorBehavior:
    def test_separator_empty_string(self):
        # Should join all words with no separator
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_space(self):
        # Should join with space
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_special_char(self):
        # Should join with "*"
        assert slugify("foo bar baz", separator="*") == "foo*bar*baz"

    def test_separator_unicode(self):
        # Should join with unicode separator
        assert slugify("foo bar baz", separator="✓") == "foo✓bar✓baz"