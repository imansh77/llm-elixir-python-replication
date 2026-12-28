# test_slugify.py

import os
import json
import pytest
import unicodedata
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_transliteration_map(tmp_path, monkeypatch):
    """
    Automatically patch the transliteration map for all tests.
    """
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "de",      # 的
        "8217": "'",        # ’
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch the module's _TRANSLIT_MAP to use this file
    import implementation

    def _load_transliteration_map():
        with open(data_file, encoding="utf-8") as f:
            return json.load(f)

    monkeypatch.setattr(implementation, "_load_transliteration_map", _load_transliteration_map)
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", _load_transliteration_map())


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
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word_fits(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_truncate_separator_edge(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self):
        assert slugify("foo    bar", separator="--") == "foo--bar"

    def test_separator_strip(self):
        assert slugify("  foo  ", separator="--") == "foo"

    def test_separator_must_be_nonempty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="bad")


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你 (20320), 好 (22909)
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignore(self):
        # Ignore 你 and 好, transliterate 世 (19990), 界 (30028)
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_mixed_ascii(self):
        assert slugify("你好 world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        assert slugify("你好，世界！") == "ni-hao-shi-jie"

    def test_unicode_with_custom_separator(self):
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_with_lowercase_false(self):
        assert slugify("你好", lowercase=False) == "Ni-Hao"

    def test_unicode_with_truncate(self):
        # "ni-hao-shi-jie" is 13 chars, truncate to 8 should yield "ni-hao"
        assert slugify("你好世界", truncate=8) == "ni-hao"

    def test_unicode_with_truncate_too_small(self):
        assert slugify("你好世界", truncate=1) is None

    def test_unicode_with_ignored_punctuation(self):
        # Ignore comma (，)
        assert slugify("你好，世界", ignore="，") == "ni-hao，shi-jie"

    def test_unicode_with_ignored_ascii_punctuation(self):
        # Ignore exclamation mark
        assert slugify("你好!世界", ignore="!") == "ni-hao!shi-jie"

    def test_unicode_with_ignored_list(self):
        # Ignore both 你 and 世
        assert slugify("你好世界", ignore=["你", "世"]) == "你-hao-世-jie"

    def test_unicode_with_non_transliterated_char(self):
        # Add a character not in translit map (e.g., emoji)
        assert slugify("你好🙂") == "ni-hao"

    def test_unicode_with_accented_latin(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ö (246) -> o
        assert slugify("Schrödinger") == "schrodinger"

    def test_unicode_with_umlaut_and_ignore(self):
        # ü (252) -> u, but ignored
        assert slugify("für", ignore="ü") == "fur"

    def test_unicode_with_multiple_ignored(self):
        # Ignore both ü and ö
        assert slugify("für öl", ignore=["ü", "ö"]) == "fur-ol"


class TestSlugifyIgnoreOption:
    def test_ignore_as_string(self):
        # Ignore 'a'
        assert slugify("a b c", ignore="a") == "a-b-c"

    def test_ignore_as_list(self):
        # Ignore 'a' and 'b'
        assert slugify("a b c", ignore=["a", "b"]) == "a-b-c"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_separator_collision(self):
        # Ignore '-' which is also the separator
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_separator_and_punctuation(self):
        # Ignore both separator and punctuation
        assert slugify("foo,bar-baz", ignore=[",", "-"]) == "foo,bar-baz"

    def test_ignore_unicode_punctuation(self):
        # Ignore unicode comma (，)
        assert slugify("foo，bar", ignore="，") == "foo，bar"

    def test_ignore_word_preserves(self):
        # Ignore a whole word
        assert slugify("foo bar", ignore=["foo"]) == "foo-bar"

    def test_ignore_empty(self):
        # ignore=None and ignore=""
        assert slugify("foo, bar", ignore=None) == "foo-bar"
        assert slugify("foo, bar", ignore="") == "foo-bar"


class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, should return input as is (after cleanup)
        assert slugify("!!!", ignore="!") == "!"

    def test_all_ignored_and_separator(self):
        # All input is ignored and is also the separator
        assert slugify("---", ignore="-", separator="-") == "---"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate is too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_separator_in_ignore(self):
        # Separator is in ignore, should not be removed
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="—") == "foo—bar"

    def test_separator_and_ignore_overlap(self):
        # Separator and ignore overlap
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # Truncate exactly fits one word
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_exact_two_words(self):
        # Truncate exactly fits two words and separator
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_with_ignored(self):
        # Truncate with ignored char that fits
        assert slugify("foo! bar", ignore="!", truncate=7) == "foo!-bar"

    def test_truncate_with_ignored_and_separator(self):
        # Truncate with ignored char and separator
        assert slugify("foo! bar", ignore="!", separator="!", truncate=7) == "foo!bar"

    def test_truncate_with_unicode(self):
        # "ni-hao-shi-jie" is 13, truncate to 5 should yield "ni"
        assert slugify("你好世界", truncate=5) == "ni"

    def test_truncate_with_unicode_and_ignore(self):
        # Ignore 你, so "你-hao-shi-jie" is 12, truncate to 5 yields "你"
        assert slugify("你好世界", ignore="你", truncate=5) == "你"

    def test_truncate_with_unicode_and_ignore_multiple(self):
        # Ignore 你 and 好, so "你好-shi-jie" is 10, truncate to 6 yields "你好"
        assert slugify("你好世界", ignore=["你", "好"], truncate=6) == "你好"

    def test_truncate_with_separator_in_ignore(self):
        # Separator is in ignore, should not be removed
        assert slugify("foo-bar", separator="-", ignore="-", truncate=7) == "foo-bar"