# test_slugify.py

import json
import os
import pytest
from unittest import mock

import implementation
from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def transliteration_data_file(tmp_path_factory):
    # Minimal transliteration data for tests
    data = {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",
        "8217": "",  # right single quote/apostrophe
    }
    file_path = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch the open function in implementation to use this file
    with mock.patch("implementation.open", mock.mock_open(read_data=json.dumps(data)), create=True):
        # Reload the module to reinitialize TRANSLITERATION_DATA
        import importlib
        importlib.reload(implementation)
        yield
        importlib.reload(implementation)  # Clean up after tests

@pytest.fixture(autouse=True)
def reload_slugify(monkeypatch, transliteration_data_file):
    # Ensure slugify uses the patched TRANSLITERATION_DATA for each test
    import importlib
    importlib.reload(implementation)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multi_char(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="★") == "foo★bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" (from test data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ascii(self):
        # "Hello 你好" => "Hello NiHao" => "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_ignored(self):
        # "你好，世界", ignore ["你", "好"]
        # "你" and "好" are preserved, "，" is removed, "世界" => "ShiJie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_partial_ignore(self):
        # "你好，世界", ignore ["你"]
        # "你" preserved, "好" transliterated, "世界" transliterated
        assert slugify("你好，世界", ignore=["你"]) == "你hao-shijie"

    def test_unicode_with_non_transliterated(self):
        # "abc Ω" (Omega not in transliteration data)
        assert slugify("abc Ω") == "abc"

class TestSlugifyDiacritics:
    def test_latin_diacritics(self):
        # "Café" => "Cafe"
        assert slugify("Café") == "cafe"

    def test_umlaut(self):
        # "für" => "fur" (ü -> u in test data)
        assert slugify("für") == "fur"

    def test_multiple_diacritics(self):
        # "naïve façade" => "naive-facade"
        assert slugify("naïve façade") == "naive-facade"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call me maybe" => "call-me-maybe", truncate=13
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_short(self):
        # "call me maybe", truncate=10, should not break words
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        # "call me maybe", truncate=2, no word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_one_word(self):
        # "foo bar baz", truncate=3, only "foo" fits
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo bar baz", truncate=7, "foo-bar" fits
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_ignored(self):
        # "你好，世界", ignore=["你"], truncate=2, only "你" fits
        assert slugify("你好，世界", ignore=["你"], truncate=2) == "你"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        # "foo@bar", ignore="@"
        assert slugify("foo@bar", ignore="@") == "foo@bar"

    def test_ignore_list(self):
        # "foo@bar#baz", ignore=["@", "#"]
        assert slugify("foo@bar#baz", ignore=["@", "#"]) == "foo@bar#baz"

    def test_ignore_unicode(self):
        # "你好", ignore="你"
        assert slugify("你好", ignore="你") == "你hao"

    def test_ignore_separator(self):
        # "foo-bar", ignore="-"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_truncate(self):
        # "foo@bar baz", ignore="@", truncate=7
        assert slugify("foo@bar baz", ignore="@", truncate=7) == "foo@bar"

    def test_ignore_with_punctuation(self):
        # "foo!bar?baz", ignore=["!", "?"]
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

class TestSlugifyEdgeCases:
    def test_only_ignored(self):
        # Input is only ignored chars
        assert slugify("@", ignore="@") == "@"

    def test_only_ignored_and_spaces(self):
        # Input is spaces and ignored chars
        assert slugify("  @  ", ignore="@") == "@"

    def test_only_spaces(self):
        assert slugify("   ") is None

    def test_separator_in_ignore(self):
        # Separator is also in ignore
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_and_ignore_overlap(self):
        # Separator is "_" and ignore is "_"
        assert slugify("foo_bar", separator="_", ignore="_") == "foo_bar"

    def test_ignore_empty_string(self):
        # ignore=""
        assert slugify("foo!bar", ignore="") == "foo-bar"

    def test_ignore_none(self):
        # ignore=None
        assert slugify("foo!bar") == "foo-bar"

    def test_truncate_zero(self):
        # truncate=0
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # truncate=-1 (should behave as if no truncation)
        assert slugify("foo bar", truncate=-1) == "foo-bar"

    def test_separator_empty_string(self):
        # separator=""
        assert slugify("foo bar baz", separator="") == "foobarbaz"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should handle valid unicode input
        assert slugify("你好") == "nihao"

    def test_non_string_input(self):
        # Should raise TypeError if input is not str
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_non_string(self):
        # Should handle ignore as list of non-str (should coerce to str)
        assert slugify("foo1bar2", ignore=[1, 2]) == "foo1bar2"

    def test_separator_non_string(self):
        # Should raise error if separator is not str
        with pytest.raises(TypeError):
            slugify("foo bar", separator=1)