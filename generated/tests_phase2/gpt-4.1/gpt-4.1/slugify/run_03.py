# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(tmp_path, monkeypatch):
    """
    Automatically patch the transliteration map for all tests.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
    }
    # Patch the _TRANSLIT_MAP in the implementation module
    import implementation
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", translit_data)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("   ") is None

    def test_numbers_and_letters(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_unicode_normalization(self):
        # é (233) transliterated to 'e'
        assert slugify("Café") == "cafe"

    def test_unicode_with_no_transliteration(self):
        # Greek letters not in translit map, so removed
        assert slugify("αβγ") is None

class TestSlugifyTransliteration:
    def test_chinese_transliteration(self):
        # 你 (20320): Ni, 好 (22909): Hao
        assert slugify("你好") == "ni-hao"

    def test_chinese_with_ignored(self):
        # Ignore 你 and 好, transliterate 世 (19990): Shi, 界 (30028): Jie
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_mixed_language(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_transliteration_with_punctuation(self):
        # "你好!" => "ni-hao"
        assert slugify("你好!") == "ni-hao"

    def test_transliteration_with_separator(self):
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_transliteration_with_lowercase_false(self):
        assert slugify("你好", lowercase=False) == "Ni-Hao"

class TestSlugifyIgnore:
    def test_ignore_single_character_str(self):
        # Ignore 'é', so it is preserved
        assert slugify("Café", ignore="é") == "café"

    def test_ignore_list_of_characters(self):
        # Ignore 'é' and '!', so both are preserved
        assert slugify("Café!", ignore=["é", "!"]) == "café"

    def test_ignore_unicode_character(self):
        # Ignore '你', transliterate '好'
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_removes_cleanup(self):
        # Ignore '!', so it is not removed
        assert slugify("hello! world!", ignore="!") == "hello!-world!"

    def test_ignore_removes_cleanup_with_separator(self):
        assert slugify("hello! world!", ignore="!", separator="_") == "hello!_world!"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" is 13, truncate to 10 => "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_shorter_than_first_word(self):
        # "hello" is 5, truncate=2, can't fit any word
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_fits_one_word(self):
        # "hello" is 5, truncate=5
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_separator(self):
        # "foo-bar-baz", truncate=7, fits "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo_bar_baz", truncate=7, fits "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignore(self):
        # "你好-shi-jie", truncate=5, fits "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) == "foo-bar"

    def test_truncate_negative(self):
        assert slugify("foo bar", truncate=-1) == "foo-bar"

class TestSlugifyInputValidation:
    def test_non_string_input_raises(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_as_non_str_or_list_raises(self):
        # ignore as int should raise TypeError in set(ignore)
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyEdgeCases:
    def test_repeated_separators_are_collapsed(self):
        # Multiple spaces become single separator
        assert slugify("foo    bar") == "foo-bar"

    def test_leading_trailing_separators_removed(self):
        # Leading/trailing spaces do not produce separators
        assert slugify("   foo bar   ") == "foo-bar"

    def test_separator_is_stripped(self):
        # Separator at start/end is stripped
        assert slugify("!foo bar!", ignore="!", separator="_") == "foo_bar"

    def test_all_ignored_but_no_alphanum(self):
        # Only ignored chars, but no alphanum, returns None
        assert slugify("!!!", ignore="!") is None

    def test_all_ignored_and_alphanum(self):
        # Only ignored chars and one letter
        assert slugify("!a!", ignore="!") == "a"

    def test_unicode_with_combining_marks(self):
        # "ü" (252) transliterated to "u"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_transliterations(self):
        # "Cañón" with "ñ" (241) -> "canon"
        assert slugify("Cañón") == "canon"

    def test_separator_longer_than_one_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_with_truncate(self):
        # "foo--bar--baz", truncate=8, fits "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=8) == "foo--bar"