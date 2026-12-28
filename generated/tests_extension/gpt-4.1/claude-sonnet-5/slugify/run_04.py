# test_slugify.py

import os
import json
import pytest

from implementation import slugify

import builtins
from unittest import mock

@pytest.fixture(autouse=True)
def transliteration_map(tmp_path, monkeypatch):
    """
    Creates a temporary slugify_data.json file in the same directory as the test,
    and patches the implementation module to reload the transliteration map from it.
    """
    # Example transliteration map for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "",         # ’ (apostrophe)
    }
    # Write to slugify_data.json in the same directory as implementation.py
    impl_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the implementation module's _TRANSLITERATION_MAP
    from implementation import _load_transliteration_map, _TRANSLITERATION_MAP
    monkeypatch.setattr("implementation._TRANSLITERATION_MAP", _load_transliteration_map())
    yield
    # Cleanup
    os.remove(data_path)


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_too_small(self):
        assert slugify("foo bar", truncate=2) is None

    def test_ascii_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_ascii_truncate_none(self):
        assert slugify("foo bar", truncate=None) == "foo-bar"

    def test_ascii_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multi(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_ascii_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_ascii_ignore_punctuation(self):
        assert slugify("foo!bar?", ignore="!?") == "foo!bar?"

    def test_ascii_ignore_list(self):
        assert slugify("foo!bar?", ignore=["!", "?"]) == "foo!bar?"

    def test_ascii_ignore_and_separator(self):
        assert slugify("foo! bar?", separator="_", ignore="!?") == "foo!_bar?"

    def test_ascii_ignore_and_truncate(self):
        assert slugify("foo! bar?", truncate=6, ignore="!?") == "foo!"

    def test_ascii_ignore_and_lowercase_false(self):
        assert slugify("FOO! BAR?", lowercase=False, ignore="!?") == "FOO!-BAR?"

    def test_ascii_ignore_multi_char(self):
        assert slugify("foo!? bar!?", ignore=["!?"], separator=":") == "foo!?:bar!?"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好 (should use transliteration map: Ni Hao)
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore 你 and 好, transliterate others
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_separator(self):
        assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_transliteration_with_truncate(self):
        # "ni-hao-shi-jie" is 13 chars, truncate to 8 should yield "ni-hao"
        assert slugify("你好，世界", truncate=8) == "ni-hao"

    def test_unicode_with_combining_marks(self):
        # é (233) -> e, ü (252) -> u, ö (246) -> o, ñ (241) -> n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_with_apostrophe(self):
        # ’ (8217) is mapped to '', so "L’année" -> "lannee"
        assert slugify("L’année") == "lannee"

    def test_unicode_with_unmapped(self):
        # Some unmapped unicode, e.g. emoji, should be removed
        assert slugify("foo😀bar") == "foo-bar"

    def test_unicode_with_ignore_and_unmapped(self):
        # Ignore emoji, so it is preserved
        assert slugify("foo😀bar", ignore="😀") == "foo😀bar"

    def test_unicode_with_ignore_and_separator(self):
        # Ignore emoji, use underscore
        assert slugify("foo😀 bar", ignore="😀", separator="_") == "foo😀_bar"

    def test_unicode_with_ignore_and_truncate(self):
        # "foo😀bar" is 6 chars + 1 emoji, truncate=4 should yield None
        assert slugify("foo😀bar", ignore="😀", truncate=4) is None
        # truncate=5 should yield "foo😀"
        assert slugify("foo😀bar", ignore="😀", truncate=5) == "foo😀"

    def test_unicode_only_ignored(self):
        # Only ignored chars, should return them as slug
        assert slugify("😀", ignore="😀") == "😀"

    def test_unicode_only_unmapped(self):
        # Only unmapped, non-ignored unicode (e.g. emoji), should return None
        assert slugify("😀") is None

    def test_unicode_mixed_with_ascii(self):
        # "foo 你好 bar" -> "foo-ni-hao-bar"
        assert slugify("foo 你好 bar") == "foo-ni-hao-bar"

    def test_unicode_with_multiple_ignored(self):
        # Ignore both 你 and 世
        assert slugify("你好世界", ignore=["你", "世"]) == "你-hao-世-jie"


class TestSlugifyValidation:
    def test_non_str_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_negative_truncate(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_ignore_empty_string(self):
        assert slugify("foo!bar", ignore="") == "foo-bar"

    def test_ignore_empty_list(self):
        assert slugify("foo!bar", ignore=[]) == "foo-bar"

    def test_ignore_list_of_empty_strings(self):
        assert slugify("foo!bar", ignore=["", ""]) == "foo-bar"

    def test_truncate_longer_than_slug(self):
        assert slugify("foo bar", truncate=100) == "foo-bar"

    def test_truncate_exact_word_boundary(self):
        # "foo-bar-baz" is 11 chars, truncate=7 should yield "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_empty(self):
        # No separator, so truncation is just a slice
        assert slugify("foobar", separator="", truncate=3) == "foo"

    def test_truncate_with_separator_multi(self):
        # "foo--bar--baz", truncate=8 should yield "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=8) == "foo--bar"

    def test_truncate_removes_all(self):
        # "foo-bar-baz", truncate=1, no word fits
        assert slugify("foo bar baz", truncate=1) is None

    def test_truncate_removes_all_with_separator(self):
        # "foo_bar_baz", truncate=2, no word fits
        assert slugify("foo bar baz", separator="_", truncate=2) is None

    def test_truncate_removes_all_with_separator_empty(self):
        # "foobarbaz", truncate=2, returns "fo"
        assert slugify("foo bar baz", separator="", truncate=2) == "fo"


class TestSlugifySeparatorAndCasing:
    def test_separator_dash(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_multi(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_lowercase_true(self):
        assert slugify("FOO BAR", lowercase=True) == "foo-bar"

    def test_lowercase_false(self):
        assert slugify("FOO BAR", lowercase=False) == "FOO-BAR"

    def test_lowercase_with_unicode(self):
        assert slugify("CAFÉ", lowercase=True) == "cafe"

    def test_lowercase_with_unicode_false(self):
        assert slugify("CAFÉ", lowercase=False) == "CAFE"

    def test_separator_and_lowercase(self):
        assert slugify("Foo Bar", separator="_", lowercase=True) == "foo_bar"

    def test_separator_and_lowercase_false(self):
        assert slugify("Foo Bar", separator="_", lowercase=False) == "Foo_Bar"


class TestSlugifyIntegration:
    def test_full_example_1(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_full_example_2(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_full_example_3(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_full_example_4(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_full_example_5(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_full_example_6(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_full_example_7(self):
        assert slugify("!!!") is None