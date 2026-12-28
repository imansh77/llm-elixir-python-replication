# test_slugify.py

import pytest
import json
import builtins
from unittest import mock

import implementation
from implementation import slugify

@pytest.fixture(autouse=True)
def mock_transliteration_data(monkeypatch):
    # Minimal transliteration data for tests
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "8217": "'",      # ’
    }
    # Patch the global TRANSLITERATION_DATA in implementation
    monkeypatch.setattr(implementation, "TRANSLITERATION_DATA", translit_data)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_numeric_string(self):
        assert slugify("123 456") == "123-456"

    def test_separator_with_special_char(self):
        assert slugify("foo bar", separator="_") == "foo_bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_is_space(self):
        assert slugify("foo bar", separator=" ") == "foo bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" -> "nihao"
        assert slugify("你好") == "nihao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "NiHao world" -> "nihao-world"
        assert slugify("你好 world") == "nihao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "NiHao，ShiJie" -> "nihao-shijie"
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accented(self):
        # "Café ü" => "Cafe u" -> "cafe-u"
        assert slugify("Café ü") == "cafe-u"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_string(self):
        # "你好，世界", ignore="你" => "你hao-shijie"
        assert slugify("你好，世界", ignore="你") == "你hao-shijie"

    def test_unicode_with_ignored_and_separator(self):
        # "你好，世界", ignore=["你"], separator="_" => "你hao_shijie"
        assert slugify("你好，世界", ignore=["你"], separator="_") == "你hao_shijie"

    def test_unicode_with_ignored_and_no_lowercase(self):
        # "你好，世界", ignore=["你"], lowercase=False => "你Hao-ShiJie"
        assert slugify("你好，世界", ignore=["你"], lowercase=False) == "你Hao-ShiJie"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call me maybe", truncate=10 => "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "foo bar baz", truncate=3 => "foo"
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_too_small(self):
        # "foo bar", truncate=1 => None (no word fits)
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_separator(self):
        # "foo bar baz", separator="_", truncate=7 => "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

    def test_truncate_with_ignored(self):
        # "你好，世界", ignore=["你"], truncate=5 => "你hao"
        assert slugify("你好，世界", ignore=["你"], truncate=5) == "你hao"

    def test_truncate_with_no_words(self):
        # "a b c", truncate=0 => None
        assert slugify("a b c", truncate=0) is None

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_chars(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_with_separator(self):
        # "foo! bar?", ignore=["!", "?"], separator="_" => "foo!_bar?"
        assert slugify("foo! bar?", ignore=["!", "?"], separator="_") == "foo!_bar?"

    def test_ignore_with_truncate(self):
        # "foo! bar? baz", ignore=["!", "?"], truncate=7 => "foo!_bar?"
        assert slugify("foo! bar? baz", ignore=["!", "?"], separator="_", truncate=7) == "foo!_bar?"

    def test_ignore_unicode(self):
        # "你好，世界", ignore="，" (Chinese comma) => "nihao，shijie"
        assert slugify("你好，世界", ignore="，") == "nihao，shijie"

    def test_ignore_separator_char(self):
        # "foo-bar", ignore="-", separator="_" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="_") == "foo-bar"

class TestSlugifyValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_ignore_is_int(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=1)

    def test_separator_is_int(self):
        with pytest.raises(TypeError):
            slugify("foo", separator=1)

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, should return the ignored chars joined by separator
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate is too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_separator_in_input(self):
        # Input contains separator, should be preserved only as separator
        assert slugify("foo-bar baz") == "foo-bar-baz"

    def test_separator_is_alphanumeric(self):
        # Separator is 'a', which is alphanumeric, should still work
        assert slugify("foo bar", separator="a") == "fooaabar"

    def test_ignore_and_separator_overlap(self):
        # Ignore and separator are the same character
        assert slugify("foo-bar", ignore="-", separator="-") == "foo-bar"

    def test_unicode_apostrophe(self):
        # Unicode apostrophe (8217) is transliterated to "'"
        assert slugify("l’amour") == "lamour"

    def test_unicode_apostrophe_ignored(self):
        # Unicode apostrophe (8217) is ignored
        assert slugify("l’amour", ignore="'") == "l'amour"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # Truncate exactly fits one word
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_ignored(self):
        # Truncate fits only ignored char
        assert slugify("!foo", ignore="!", truncate=1) == "!"

    def test_truncate_with_separator_and_ignored(self):
        # Truncate fits ignored char and separator
        assert slugify("!foo bar", ignore="!", separator="_", truncate=2) == "!"

class TestSlugifyNormalization:
    def test_nfd_normalization(self):
        # "é" (233) should be transliterated to "e"
        assert slugify("éclair") == "eclair"

    def test_nfc_normalization(self):
        # "e\u0301" (e + combining acute) should be "e"
        assert slugify("e\u0301clair") == "eclair"

    def test_combining_diacritics(self):
        # "ü" (252) should be "u"
        assert slugify("für") == "fur"

    def test_combining_diacritics_ignored(self):
        # "ü" (252) is ignored, so remains
        assert slugify("für", ignore="ü") == "für"