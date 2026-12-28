# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
    """
    Patch the transliteration map file for deterministic tests.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "",         # ’ (apostrophe, mapped to nothing)
    }
    data_path = tmp_path / "slugify_data.json"
    data_path.write_text(json.dumps(translit_data), encoding="utf-8")

    # Patch the module's _TRANSLIT_MAP to use our test file
    import implementation
    monkeypatch.setattr(
        implementation,
        "_TRANSLIT_MAP",
        translit_data
    )
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("    ") is None

    def test_separator_must_be_nonempty_string(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

        with pytest.raises(ValueError):
            slugify("foo", separator=123)

    def test_input_must_be_string(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_truncate_must_be_positive_int(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="a")

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore as string, not list
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "abcΩ" (Omega not in map) => "abc"
        assert slugify("abcΩ") == "abc"

    def test_unicode_with_accented_characters(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_transliterations(self):
        # "für élève" => "fur-eleve"
        assert slugify("für élève") == "fur-eleve"

    def test_unicode_with_ignored_punctuation(self):
        # "foo—bar", ignore em dash (8212, not in map) => "foo-bar"
        assert slugify("foo—bar") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call me" (7 chars), truncate=7
        assert slugify("call me", truncate=7) == "call-me"

    def test_truncate_cuts_last_word(self):
        # "call me maybe", truncate=10 => "call-me"
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small_for_any_word(self):
        # "hello world", truncate=1 => None
        assert slugify("hello world", truncate=1) is None

    def test_truncate_just_fits_one_word(self):
        # "hello world", truncate=5 => "hello"
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 => "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

class TestSlugifyIgnore:
    def test_ignore_single_character(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_characters(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_nonexistent_character(self):
        # "foobar", ignore="!" => "foobar"
        assert slugify("foobar", ignore="!") == "foobar"

    def test_ignore_with_separator_and_truncate(self):
        # "foo! bar! baz!", ignore="!", separator="_", truncate=9 => "foo!_bar!"
        assert slugify("foo! bar! baz!", ignore="!", separator="_", truncate=9) == "foo!_bar!"

    def test_ignore_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyEdgeCases:
    def test_all_ignored_characters(self):
        # "!!!", ignore="!" => "!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_characters_with_truncate(self):
        # "!!!", ignore="!", truncate=2 => "!!"
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_all_ignored_characters_with_separator(self):
        # "!!! !!!", ignore="!", separator="_" => "!!!_!!!"
        assert slugify("!!! !!!", ignore="!", separator="_") == "!!!_!!!"

    def test_ignored_and_transliterated_mix(self):
        # "你!好", ignore="!" => "ni!hao"
        assert slugify("你!好", ignore="!") == "ni!hao"

    def test_ignored_and_non_alnum_mix(self):
        # "foo@bar#baz", ignore=["@", "#"] => "foo@bar#baz"
        assert slugify("foo@bar#baz", ignore=["@", "#"]) == "foo@bar#baz"

    def test_ignored_and_separator_overlap(self):
        # "foo-bar", ignore="-", separator="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="-") == "foo-bar"

    def test_separator_not_in_slug(self):
        # "foo bar", separator="xyz" => "fooxyzbar"
        assert slugify("foo bar", separator="xyz") == "fooxyzbar"

    def test_strip_leading_trailing_separators(self):
        # "  foo  ", separator="-" => "foo"
        assert slugify("  foo  ", separator="-") == "foo"

    def test_multiple_spaces_and_punctuation(self):
        # "foo   ,,,   bar" => "foo-bar"
        assert slugify("foo   ,,,   bar") == "foo-bar"