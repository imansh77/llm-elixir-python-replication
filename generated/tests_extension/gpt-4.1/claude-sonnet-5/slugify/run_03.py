# test_slugify.py

import os
import json
import pytest
from unittest import mock

import implementation
from implementation import slugify

import tempfile

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a temporary slugify_data.json file in the same directory as implementation.py,
    and ensures the implementation loads it from there.
    """
    # Example transliteration data for tests
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
    }
    # Find the directory of implementation.py
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    # Write the transliteration data
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Clear the lru_cache so the new file is loaded
    implementation._load_transliteration_data.cache_clear()
    yield
    # Cleanup
    try:
        os.remove(data_path)
    except FileNotFoundError:
        pass
    implementation._load_transliteration_data.cache_clear()


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_separator_empty(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_short(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_zero(self):
        assert slugify("call me maybe", truncate=0) is None

    def test_type_error_on_non_str(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_unicode(self):
        assert slugify("foo bar baz", separator="★") == "foo★bar★baz"


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration_basic(self):
        # "é" (233) -> "e"
        assert slugify("Café") == "cafe"

    def test_unicode_transliteration_multiple(self):
        # "ü" (252) -> "u", "ö" (246) -> "o", "ñ" (241) -> "n"
        assert slugify("für élève año") == "fur-eleve-ano"

    def test_unicode_transliteration_with_punctuation(self):
        assert slugify("¡Hola, señor!") == "hola-senor"

    def test_mixed_language(self):
        # "你好" (20320, 22909) -> "NiHao"
        assert slugify("你好") == "nihao"

    def test_mixed_language_with_separator(self):
        assert slugify("你好 世界") == "nihao-shijie"

    def test_mixed_language_with_ignore(self):
        # ignore ["你", "好"], so "你好，世界" -> "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_ignore_as_string(self):
        # ignore "你", so "你好" -> "你hao"
        assert slugify("你好", ignore="你") == "你hao"

    def test_ignore_preserves_case(self):
        # ignore "你", lowercase=False
        assert slugify("你好", ignore="你", lowercase=False) == "你Hao"

    def test_ignore_with_punctuation(self):
        # ignore "!", so it is preserved
        assert slugify("Hello!", ignore="!") == "hello!"

    def test_ignore_with_multiple_chars(self):
        # ignore "!", "o"
        assert slugify("Hello!", ignore=["!", "o"]) == "hellO!"

    def test_ignore_with_separator_in_ignore(self):
        # ignore "-", so it is preserved even if separator is "-"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_unicode_with_no_transliteration(self):
        # Character not in lookup and not ASCII, e.g. emoji, is removed
        assert slugify("foo😀bar") == "foo-bar"

    def test_unicode_with_partial_transliteration(self):
        # "你好, 世界" -> "nihao-shijie"
        assert slugify("你好, 世界") == "nihao-shijie"

    def test_unicode_with_truncate(self):
        # "你好 世界" -> "nihao-shijie", truncate=5 should only fit "nihao"
        assert slugify("你好 世界", truncate=5) == "nihao"

    def test_unicode_with_truncate_none_fit(self):
        # "你好 世界" -> "nihao-shijie", truncate=2, no word fits
        assert slugify("你好 世界", truncate=2) is None

    def test_unicode_with_truncate_partial_word(self):
        # Should not break words, so truncate=7 only fits "nihao"
        assert slugify("你好 世界", truncate=7) == "nihao"

    def test_unicode_with_truncate_both_fit(self):
        # "nihao-shijie" is 12 chars, truncate=12 fits both
        assert slugify("你好 世界", truncate=12) == "nihao-shijie"


class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is in ignore, should return the joined ignored chars
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_with_spaces(self):
        # Spaces are not ignored, so they are replaced by separator
        assert slugify("! ! !", ignore="!") == "!-!-!"

    def test_ignore_and_truncate(self):
        # "你好, 世界", ignore="你", truncate=5, only "你" fits
        assert slugify("你好, 世界", ignore="你", truncate=1) == "你"
        assert slugify("你好, 世界", ignore="你", truncate=2) == "你"
        # "你-hao-shijie", truncate=4, only "你" fits
        assert slugify("你好 世界", ignore="你", truncate=4) == "你"

    def test_ignore_and_separator(self):
        # ignore is the same as separator, should not be removed
        assert slugify("foo-bar", ignore="-", separator="-") == "foo-bar"

    def test_ignore_is_empty_string(self):
        # ignore="" should behave as no ignore
        assert slugify("foo!bar", ignore="") == "foo-bar"

    def test_ignore_is_empty_list(self):
        # ignore=[] should behave as no ignore
        assert slugify("foo!bar", ignore=[]) == "foo-bar"

    def test_ignore_is_space(self):
        # ignore=" ", so spaces are preserved, but separator is still used
        assert slugify("foo bar", ignore=" ") == "foo bar"

    def test_separator_is_ignored_char(self):
        # separator is "!", and ignore="!", so "!" is preserved
        assert slugify("foo!bar", separator="!", ignore="!") == "foo!bar"

    def test_separator_is_removed_char(self):
        # separator is "!", but not ignored, so "!" is not preserved in output
        assert slugify("foo!bar", separator="!") == "foo!bar"

    def test_input_with_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_with_only_spaces(self):
        assert slugify("     ") is None

    def test_input_with_only_ignored_spaces(self):
        # ignore=" ", so spaces are preserved, but no words
        assert slugify("     ", ignore=" ") is None

    def test_input_with_mixed_ignored_and_non_ignored(self):
        # ignore="!", so "!" is preserved, but no alphanumerics
        assert slugify("!!!", ignore="!") == "!!!"

    def test_input_with_non_utf8(self):
        # Should not raise, as input is always str
        assert slugify("foo") == "foo"

    def test_input_with_surrogate_pairs(self):
        # Emoji (not in lookup) is removed
        assert slugify("foo\U0001F600bar") == "foo-bar"

    def test_input_with_combining_marks(self):
        # "e\u0301" is "é", should be transliterated to "e"
        assert slugify("Cafe\u0301") == "cafe"

    def test_input_with_multiple_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_input_with_multiple_separators(self):
        assert slugify("foo, bar; baz!") == "foo-bar-baz"

    def test_input_with_dash_in_word(self):
        # dash is not preserved unless in ignore
        assert slugify("foo-bar") == "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_input_with_underscore(self):
        # underscore is removed unless in ignore
        assert slugify("foo_bar") == "foo-bar"
        assert slugify("foo_bar", ignore="_") == "foo_bar"

    def test_input_with_numbers(self):
        assert slugify("foo123bar") == "foo123bar"

    def test_input_with_numbers_and_punctuation(self):
        assert slugify("foo123!bar") == "foo123bar"

    def test_input_with_numbers_and_unicode(self):
        # "你好123" -> "nihao123"
        assert slugify("你好123") == "nihao123"

    def test_input_with_numbers_and_ignored_unicode(self):
        # ignore="你", so "你hao123"
        assert slugify("你好123", ignore="你") == "你hao123"