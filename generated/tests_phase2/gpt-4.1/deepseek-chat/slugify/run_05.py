# test_slugify.py

import pytest
import json
import os
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_map(tmp_path, monkeypatch):
    """
    Fixture to create a temporary slugify_data.json file and patch the implementation to use it.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "8217": "",       # ’ (apostrophe)
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)

    # Patch the implementation to load from our temp file
    import implementation
    monkeypatch.setattr(
        implementation,
        "_load_transliteration_data",
        lambda: translit_data
    )
    # Force reload of transliteration map
    monkeypatch.setattr(
        implementation,
        "_TRANSLITERATION_MAP",
        translit_data
    )


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_numbers_and_letters(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_multi_char(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_unicode_ascii_equivalent(self):
        assert slugify("Café") == "cafe"

    def test_unicode_with_transliteration(self):
        # é (233) -> e
        assert slugify("résumé") == "resume"

    def test_unicode_umlaut(self):
        # ü (252) -> u
        assert slugify("für") == "fur"

    def test_unicode_mixed(self):
        # "你好" (20320, 22909) -> "Ni", "Hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好, world!" -> "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_ignored(self):
        # "你好，世界", ignore ["你", "好"]
        # "你" and "好" preserved, "世" (19990) -> "Shi", "界" (30028) -> "Jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_punctuation(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_unicode_with_ignored_list(self):
        # ignore both comma and exclamation
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,bar!"

    def test_unicode_with_ignored_and_separator(self):
        # ignore comma, custom separator
        assert slugify("foo, bar", ignore=",", separator="_") == "foo,bar"

    def test_unicode_with_ignored_and_lowercase_false(self):
        # ignore "你", keep casing
        assert slugify("你好", ignore="你", lowercase=False) == "你-Hao"

    def test_unicode_with_ignored_and_truncate(self):
        # ignore "你", truncate to 3 (should only fit "你")
        assert slugify("你好", ignore="你", truncate=3) == "你"

    def test_unicode_with_ignored_and_truncate_none_fit(self):
        # ignore "你", truncate to 1 (should return None)
        assert slugify("你好", ignore="你", truncate=1) is None

    def test_truncate_exact(self):
        # "call-me-maybe" (13), truncate=10 -> "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_partial_word(self):
        # "foo-bar-baz" (11), truncate=7 -> "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_too_small(self):
        # "foo-bar" (7), truncate=2 -> None
        assert slugify("foo bar", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "foo-bar" (7), truncate=3 -> "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator_length(self):
        # "foo--bar" (8), separator="--", truncate=5 -> "foo"
        assert slugify("foo bar", separator="--", truncate=5) == "foo"

    def test_truncate_with_separator_length_word_fits(self):
        # "foo--bar" (8), separator="--", truncate=8 -> "foo--bar"
        assert slugify("foo bar", separator="--", truncate=8) == "foo--bar"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) == "foo-bar"

    def test_truncate_negative(self):
        assert slugify("foo bar", truncate=-1) == "foo-bar"

    def test_truncate_none(self):
        assert slugify("foo bar", truncate=None) == "foo-bar"

    def test_ignore_empty_list(self):
        assert slugify("foo, bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_string(self):
        assert slugify("foo, bar", ignore="") == "foo-bar"

    def test_ignore_none(self):
        assert slugify("foo, bar", ignore=None) == "foo-bar"

    def test_input_with_non_utf8_but_valid(self):
        # Should handle any valid str, even if it contains unusual unicode
        assert slugify("𝔘𝔫𝔦𝔠𝔬𝔡𝔢") == "unicode"

    def test_input_with_only_ignored(self):
        # Only ignored chars, should return None
        assert slugify("!!!", ignore="!") is None

    def test_input_with_ignored_and_valid(self):
        # "foo!!!bar", ignore="!", should keep "!" in output
        assert slugify("foo!!!bar", ignore="!") == "foo!!!bar"

    def test_input_with_ignored_and_punctuation_only(self):
        # "!!!", ignore="!", should return None (no alphanum)
        assert slugify("!!!", ignore="!") is None

    def test_input_with_ignored_and_separator(self):
        # "foo, bar", ignore=",", separator="_"
        assert slugify("foo, bar", ignore=",", separator="_") == "foo,bar"

    def test_input_with_ignored_and_lowercase_false(self):
        # "Foo, Bar", ignore=",", lowercase=False
        assert slugify("Foo, Bar", ignore=",", lowercase=False) == "Foo,Bar"

    def test_input_with_ignored_and_truncate(self):
        # "foo, bar", ignore=",", truncate=7 -> "foo,bar"
        assert slugify("foo, bar", ignore=",", truncate=7) == "foo,bar"

    def test_input_with_ignored_and_truncate_none_fit(self):
        # "foo, bar", ignore=",", truncate=2 -> None
        assert slugify("foo, bar", ignore=",", truncate=2) is None

    def test_input_with_ignored_and_truncate_one_word(self):
        # "foo, bar", ignore=",", truncate=4 -> "foo"
        assert slugify("foo, bar", ignore=",", truncate=4) == "foo"

    def test_input_with_ignored_and_truncate_separator(self):
        # "foo, bar", ignore=",", separator="--", truncate=5 -> "foo"
        assert slugify("foo, bar", ignore=",", separator="--", truncate=5) == "foo"

    def test_input_with_ignored_and_truncate_separator_word_fits(self):
        # "foo, bar", ignore=",", separator="--", truncate=8 -> "foo--bar"
        assert slugify("foo, bar", ignore=",", separator="--", truncate=8) == "foo--bar"

    def test_input_with_ignored_and_truncate_zero(self):
        assert slugify("foo, bar", ignore=",", truncate=0) == "foo,bar"

    def test_input_with_ignored_and_truncate_negative(self):
        assert slugify("foo, bar", ignore=",", truncate=-1) == "foo,bar"

    def test_input_with_ignored_and_truncate_none(self):
        assert slugify("foo, bar", ignore=",", truncate=None) == "foo,bar"