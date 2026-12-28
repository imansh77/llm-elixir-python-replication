# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    # Prepare a minimal slugify_data.json for all tests
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "252": "u",       # ü
        "252": "u",       # ü
        "8217": "",       # ’ (apostrophe)
    }
    # Write to the working directory as slugify_data.json
    with open("slugify_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f)
    yield
    # Cleanup after tests
    os.remove("slugify_data.json")


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_unicode_accented(self):
        assert slugify("Café déjà vu") == "cafe-deja-vu"

    def test_unicode_umlaut(self):
        assert slugify("für ökonomische Gründe") == "fur-okonomische-grunde"

    def test_unicode_apostrophe(self):
        assert slugify("L’été d’André") == "lete-dandre"

    def test_unicode_mixed(self):
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_mixed_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_mixed_with_ignore_str(self):
        # ignore as string, each char is preserved
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_mixed_with_ignore_list(self):
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_mixed_with_ignore_multiple(self):
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好世-jie"

    def test_unicode_mixed_with_separator(self):
        assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_mixed_with_separator_and_ignore(self):
        assert slugify("你好，世界", separator="_", ignore=["你"]) == "你_hao_shi_jie"

    def test_unicode_mixed_with_separator_and_lowercase_false(self):
        assert slugify("你好，世界", separator="_", lowercase=False) == "Ni_Hao_Shi_Jie"

    def test_unicode_mixed_with_separator_and_lowercase_false_and_ignore(self):
        assert slugify("你好，世界", separator="_", lowercase=False, ignore=["你"]) == "你_Hao_Shi_Jie"

    def test_unicode_with_numbers(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_unicode_with_symbols(self):
        assert slugify("foo@bar#baz!") == "foo-bar-baz"

    def test_unicode_with_ignored_symbol(self):
        assert slugify("foo@bar#baz!", ignore="@") == "foo@bar-baz"

    def test_unicode_with_ignored_symbols_list(self):
        assert slugify("foo@bar#baz!", ignore=["@", "#"]) == "foo@bar#baz"

    def test_unicode_with_ignored_symbols_str(self):
        assert slugify("foo@bar#baz!", ignore="@#") == "foo@bar#baz"

    def test_unicode_with_ignored_and_separator(self):
        assert slugify("foo@bar#baz!", ignore="@#", separator="_") == "foo@bar#baz"

    def test_unicode_with_ignored_and_lowercase_false(self):
        assert slugify("foo@Bar#Baz!", ignore="@#", lowercase=False) == "foo@Bar#Baz"

    def test_unicode_with_ignored_and_separator_and_lowercase_false(self):
        assert slugify("foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False) == "foo@Bar#Baz"

    def test_unicode_with_ignored_and_separator_and_lowercase_false_and_truncate(self):
        assert slugify("foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False, truncate=7) == "foo@Bar"

    def test_unicode_with_ignored_and_separator_and_truncate(self):
        assert slugify("foo@bar#baz!", ignore="@#", separator="_", truncate=7) == "foo@bar"

    def test_unicode_with_ignored_and_truncate(self):
        assert slugify("foo@bar#baz!", ignore="@#", truncate=7) == "foo@bar"

    def test_unicode_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_unicode_with_truncate_exact(self):
        # "call-me" is 7, "call-me-maybe" is 13, so with truncate=13, full slug fits
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_unicode_with_truncate_too_small(self):
        # "call" is 4, "call-me" is 7, so with truncate=3, nothing fits
        assert slugify("Call me maybe", truncate=3) is None

    def test_unicode_with_truncate_one_word(self):
        # "call" is 4, so with truncate=4, only "call" fits
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_unicode_with_truncate_two_words(self):
        # "call-me" is 7, so with truncate=7, "call-me" fits
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_unicode_with_truncate_separator_empty(self):
        # No separator, so "callmemaybe" is 11, truncate=5, only "callm" fits
        assert slugify("Call me maybe", separator="", truncate=5) == "callm"

    def test_unicode_with_truncate_separator_empty_and_ignore(self):
        # No separator, ignore "m", so "callmemaybe" -> "callmemaybe", truncate=5, "callm"
        assert slugify("Call me maybe", separator="", ignore="m", truncate=5) == "callm"

    def test_unicode_with_truncate_and_ignore(self):
        # "call-me-maybe", ignore "m", truncate=8, "call-me"
        assert slugify("Call me maybe", ignore="m", truncate=8) == "call-me"

    def test_unicode_with_truncate_and_ignore_all(self):
        # ignore all letters, so slug is empty, returns None
        assert slugify("abc", ignore="abc", truncate=10) is None

    def test_unicode_with_truncate_and_separator_and_ignore(self):
        # "foo@bar#baz!", ignore="@#", separator="_", truncate=10
        # "foo@bar#baz", truncate=10, "foo@bar#"
        assert slugify("foo@bar#baz!", ignore="@#", separator="_", truncate=10) == "foo@bar#"

    def test_unicode_with_truncate_and_separator_and_ignore_and_lowercase_false(self):
        # "foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False, truncate=10
        assert slugify("foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False, truncate=10) == "foo@Bar#"

    def test_unicode_with_truncate_and_separator_and_lowercase_false(self):
        # "foo Bar Baz", separator="_", lowercase=False, truncate=7
        assert slugify("foo Bar Baz", separator="_", lowercase=False, truncate=7) == "Foo_Bar"

    def test_unicode_with_truncate_and_separator(self):
        # "foo bar baz", separator="_", truncate=7
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_unicode_with_truncate_and_separator_empty(self):
        # "foo bar baz", separator="", truncate=7
        assert slugify("foo bar baz", separator="", truncate=7) == "foobar"

    def test_unicode_with_truncate_and_separator_empty_and_lowercase_false(self):
        # "Foo Bar Baz", separator="", lowercase=False, truncate=7
        assert slugify("Foo Bar Baz", separator="", lowercase=False, truncate=7) == "FooBar"

    def test_unicode_with_truncate_and_separator_empty_and_lowercase_false_and_ignore(self):
        # "Foo Bar Baz", separator="", lowercase=False, ignore="B", truncate=7
        assert slugify("Foo Bar Baz", separator="", lowercase=False, ignore="B", truncate=7) == "FooBar"

    def test_unicode_with_truncate_and_separator_empty_and_ignore(self):
        # "foo bar baz", separator="", ignore="b", truncate=7
        assert slugify("foo bar baz", separator="", ignore="b", truncate=7) == "foobarb"

    def test_unicode_with_truncate_and_ignore_and_lowercase_false(self):
        # "Foo Bar Baz", ignore="B", lowercase=False, truncate=7
        assert slugify("Foo Bar Baz", ignore="B", lowercase=False, truncate=7) == "Foo-Bar"

    def test_unicode_with_truncate_and_ignore_and_separator(self):
        # "foo@bar#baz!", ignore="@#", separator="_", truncate=7
        assert slugify("foo@bar#baz!", ignore="@#", separator="_", truncate=7) == "foo@bar"

    def test_unicode_with_truncate_and_ignore_and_separator_and_lowercase_false(self):
        # "foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False, truncate=7
        assert slugify("foo@Bar#Baz!", ignore="@#", separator="_", lowercase=False, truncate=7) == "foo@Bar"

    def test_unicode_with_truncate_and_ignore_and_separator_empty(self):
        # "foo@bar#baz!", ignore="@#", separator="", truncate=7
        assert slugify("foo@bar#baz!", ignore="@#", separator="", truncate=7) == "foo@bar"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false(self):
        # "foo@Bar#Baz!", ignore="@#", separator="", lowercase=False, truncate=7
        assert slugify("foo@Bar#Baz!", ignore="@#", separator="", lowercase=False, truncate=7) == "foo@Bar"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore(self):
        # "foo@Bar#Baz!", ignore="@#B", separator="", lowercase=False, truncate=7
        assert slugify("foo@Bar#Baz!", ignore="@#B", separator="", lowercase=False, truncate=7) == "foo@Bar"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=7
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=7) == "foo@Bar"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_too_small(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=1
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=1) is None

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_exact(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=10
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=10) == "foo@Bar#B"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_long(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=20
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=20) == "foo@Bar#Baz!"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_longer(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=50
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=50) == "foo@Bar#Baz!"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_short(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=5
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=5) == "foo@Ba"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_very_short(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=2
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=2) == "fo"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_none(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=None
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=None) == "foo@Bar#Baz!"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_zero(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=0
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=0) is None

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_negative(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=-1
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=-1) is None

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_large(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=100
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=100) == "foo@Bar#Baz!"

    def test_unicode_with_truncate_and_ignore_and_separator_empty_and_lowercase_false_and_ignore_all_and_truncate_large_negative(self):
        # "foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=-100
        assert slugify("foo@Bar#Baz!", ignore="foo@Bar#Baz!", separator="", lowercase=False, truncate=-100) is None