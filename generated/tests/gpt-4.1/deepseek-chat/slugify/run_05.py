# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

import builtins

@pytest.fixture(scope="module", autouse=True)
def transliteration_map(tmp_path_factory):
    """
    Create a temporary slugify_data.json file in the test directory
    and patch the implementation to load it.
    """
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’ (right single quote)
    }
    test_dir = os.path.dirname(__file__)
    data_path = os.path.join(test_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    yield
    os.remove(data_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_numbers_and_letters(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好, world!" -> "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320, 22909, 65292, 19990, 30028)
        # 65292 is '，' (Chinese comma), not in translit map, so removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accent(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü (252) -> u
        assert slugify("für") == "fur"

    def test_unicode_with_ignored_punctuation(self):
        # ’ (8217) is mapped to "'" in translit map
        assert slugify("rock’n’roll") == "rock'n'roll"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # Ignore "你", so it is preserved, "好" is transliterated
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_list(self):
        # Ignore both "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo, bar", ignore=",") == "foo,-bar"

    def test_ignore_multiple_punctuation(self):
        # Ignore comma and exclamation
        assert slugify("foo, bar! baz", ignore=[",", "!"]) == "foo,-bar!-baz"

    def test_ignore_nonexistent_char(self):
        # Ignore char not present, should have no effect
        assert slugify("foo bar", ignore="x") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" is 13, truncate=13, should return full slug
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_short(self):
        # "call-me-maybe" is 13, truncate=10, should fit "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # Each word is at least 4, truncate=2, nothing fits
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_one_word(self):
        # "call" is 4, "me" is 2, "maybe" is 5
        assert slugify("Call me maybe", truncate=4) == "call"
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_with_separator(self):
        # "foo-bar-baz", truncate=7, "foo-bar" (3+1+3=7)
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo_bar_baz", truncate=7, "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignore(self):
        # "你-hao-shi-jie", truncate=5, "你-hao"
        assert slugify("你好世界", ignore="你", truncate=5) == "你-hao"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # All chars are ignored, so preserved
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_whitespace(self):
        # Only ignored chars and whitespace, should collapse to ignored chars
        assert slugify("  ! ! !  ", ignore=["!"]) == "!!!"

    def test_only_ignored_and_punctuation(self):
        # Only ignored chars and other punctuation, only ignored preserved
        assert slugify("!@#", ignore=["!"]) == "!"

    def test_truncate_with_no_fit(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_ignore_and_truncate(self):
        # "你-hao-shi-jie", ignore="你", truncate=2, only "你" fits
        assert slugify("你好世界", ignore="你", truncate=1) is None
        assert slugify("你好世界", ignore="你", truncate=2) == "你"

    def test_separator_long(self):
        # Separator is "--", "foo--bar--baz"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        # Separator is unicode, e.g., "•"
        assert slugify("foo bar baz", separator="•") == "foo•bar•baz"

    def test_ignore_unicode(self):
        # Ignore "好" (22909), so preserved, others transliterated
        assert slugify("你好世界", ignore="好") == "ni-好-shi-jie"

    def test_unicode_normalization(self):
        # "e\u0301" is "é" as 'e' + combining acute accent
        assert slugify("Cafe\u0301") == "cafe"

    def test_input_with_tabs_and_newlines(self):
        # Tabs and newlines treated as whitespace
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_with_mixed_numbers(self):
        assert slugify("foo 123 bar") == "foo-123-bar"

    def test_input_with_non_utf8(self):
        # Should not raise, as input is always str
        assert slugify("foo\u20acbar") == "foo-bar"  # € (8364) not in map, removed

class TestSlugifyNoneCases:
    def test_none_input(self):
        # Not allowed by type, but if passed, should return None or raise
        with pytest.raises(TypeError):
            slugify(None)

    def test_truncate_zero(self):
        # Truncate=0, nothing fits
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # Negative truncate, should ignore and return full slug
        assert slugify("foo bar", truncate=-1) == "foo-bar"