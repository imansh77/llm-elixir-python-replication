# test_slugify.py

import os
import json
import pytest
import unicodedata
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
    """
    Automatically patch the transliteration map for all tests.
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
        "8217": "'",        # ’
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the module's _TRANSLIT_MAP to use this file
    import implementation
    monkeypatch.setattr(
        implementation,
        "_TRANSLIT_MAP",
        translit_data,
        raising=False
    )
    # Patch os.path.dirname(__file__) to tmp_path for _load_transliteration_map if needed
    monkeypatch.setattr(
        implementation,
        "_load_transliteration_map",
        lambda: translit_data,
        raising=False
    )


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
        assert slugify("foo bar baz", truncate=11) == "foo-bar-baz"

    def test_ascii_truncate_too_small(self):
        assert slugify("foo bar", truncate=2) is None

    def test_ascii_truncate_one_word_fits(self):
        assert slugify("foo bar", truncate=3) == "foo"

    def test_ascii_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_ascii_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_only_whitespace(self):
        assert slugify("    ") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_strip(self):
        assert slugify("foo-bar", separator="-") == "foo-bar"

    def test_ascii_separator_strip_leading_trailing(self):
        assert slugify("  foo  bar  ", separator="--") == "foo--bar"

    def test_ascii_separator_in_word(self):
        assert slugify("foo-bar", separator=":") == "foo:bar"

    def test_ascii_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_ascii_separator_nonstring(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=1)


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (should use translit map: Ni Hao)
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignored(self):
        # 你好，世界 with ignore=["你", "好"]
        # 你 and 好 preserved, 世 and 界 transliterated
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_transliteration_with_ignore_list(self):
        # ignore as list
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_transliteration_with_punctuation(self):
        # 你好！ should ignore punctuation
        assert slugify("你好！") == "ni-hao"

    def test_unicode_transliteration_with_mixed_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_transliteration_with_diacritics(self):
        # é (233) -> e, ü (252) -> u, ö (246) -> o, ñ (241) -> n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_transliteration_with_apostrophe(self):
        # ’ (8217) in translit map, should be removed unless ignored
        assert slugify("L’amour d’été") == "lamour-dete"
        assert slugify("L’amour d’été", ignore="’") == "l’amour-dete"

    def test_unicode_transliteration_with_nonlatin(self):
        # Should skip characters not in map and not letters/numbers
        assert slugify("你好🙂") == "ni-hao"

    def test_unicode_transliteration_with_symbols(self):
        # Should skip symbols
        assert slugify("foo © bar") == "foo-bar"

    def test_unicode_transliteration_with_numbers(self):
        # Numbers should be preserved
        assert slugify("foo 123 bar") == "foo-123-bar"

    def test_unicode_transliteration_with_mixed_case(self):
        # Lowercase applies after transliteration
        assert slugify("ÉLÉPHANT") == "elephant"


class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_chars(self):
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_word(self):
        # If ignore is a word, each char is preserved
        assert slugify("foo!bar", ignore="foo") == "foo!bar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_empty_list(self):
        assert slugify("foo!bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_str(self):
        assert slugify("foo!bar", ignore="") == "foo-bar"


class TestSlugifyInputValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_separator_none(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=None)

    def test_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_truncate_nonint(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate="a")

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-5)


class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_whitespace(self):
        assert slugify("  !!  ", ignore="!") == "!!"

    def test_truncate_removes_all(self):
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_removes_all_with_separator(self):
        assert slugify("foo bar", truncate=2) is None

    def test_truncate_removes_all_with_ignore(self):
        assert slugify("!!!", ignore="!", truncate=1) is None

    def test_separator_in_word(self):
        # Separator in word should be removed from word
        assert slugify("foo-bar", separator="-") == "foo-bar"
        assert slugify("foo-bar", separator=":") == "foo:bar"

    def test_separator_strip(self):
        # Leading/trailing separators should be stripped
        assert slugify("  foo  bar  ", separator="--") == "foo--bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="—") == "foo—bar"

    def test_ignore_separator_char(self):
        # If separator is in ignore, it should still be preserved in output
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_separator_and_truncate(self):
        # If separator is ignored, truncation should still work
        assert slugify("foo-bar-baz", separator="-", ignore="-", truncate=7) == "foo-bar"

    def test_ignore_and_truncate_removes_all(self):
        assert slugify("!!!", ignore="!", truncate=1) is None

    def test_unicode_normalization(self):
        # NFKC normalization: full-width to ASCII
        fullwidth = "Ｆｏｏ　Ｂａｒ"  # Full-width characters and ideographic space
        assert slugify(fullwidth) == "foo-bar"