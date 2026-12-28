# test_slugify.py

import pytest
import json
import os
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_data(tmp_path, monkeypatch):
    """
    Creates a temporary slugify_data.json file and patches the open function
    so that the implementation loads this file.
    """
    # Example transliteration data for tests
    data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "de",      # 的
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch open to use our file
    orig_open = open

    def open_patch(path, *args, **kwargs):
        if os.path.basename(path) == "slugify_data.json":
            return orig_open(file_path, *args, **kwargs)
        return orig_open(path, *args, **kwargs)

    with mock.patch("builtins.open", open_patch):
        # Patch the module-level TRANSLITERATION_DATA
        import implementation
        implementation.TRANSLITERATION_DATA = implementation.load_transliteration_data()
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase_preserved(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == None

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multi(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration_basic(self):
        # "你好" => "NiHao" (from transliteration data), then lowercased and separated
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" => "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" (comma is removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accented_letters(self):
        # "Café Über" => "Cafe Uber"
        assert slugify("Café Über") == "cafe-uber"

    def test_unicode_with_umlaut_and_separator(self):
        # "Schrödinger" => "Schrodinger"
        assert slugify("Schrödinger", lowercase=False) == "Schrodinger"

    def test_unicode_with_multiple_transliterations(self):
        # "你好，世界的" => "nihao-shijiede"
        assert slugify("你好，世界的") == "nihao-shijiede"

class TestSlugifyIgnoreOption:
    def test_ignore_single_character(self):
        # "你好" with ignore "你" => "你hao"
        assert slugify("你好", ignore="你") == "你hao"

    def test_ignore_multiple_characters_list(self):
        # "你好，世界" with ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_ignore_punctuation(self):
        # "foo,bar" with ignore=","
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_and_truncate(self):
        # "你好 世界" with ignore="你", truncate=5
        # "你hao-shijie" -> "你hao"
        assert slugify("你好 世界", ignore="你", truncate=5) == "你hao"

    def test_ignore_nonexistent_character(self):
        # "foo bar" with ignore="z" (not present)
        assert slugify("foo bar", ignore="z") == "foo-bar"

    def test_ignore_separator_character(self):
        # "foo-bar" with ignore="-"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_only_ignored_characters(self):
        # All input is ignored, so slug is just those characters
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_punctuation(self):
        # Input: "!!!???" with ignore="!?"
        assert slugify("!!!???", ignore="!?") == "!!!???"

    def test_truncate_removes_all(self):
        # "foo bar" with truncate=1 (no word fits)
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar" with truncate=3 (fits "foo")
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo bar baz" with truncate=7 ("foo-bar")
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_and_ignore(self):
        # "你好 世界" with ignore="你", truncate=6 ("你hao")
        assert slugify("你好 世界", ignore="你", truncate=6) == "你hao"

    def test_separator_is_removed_if_not_between_words(self):
        # "foo" with separator="_"
        assert slugify("foo", separator="_") == "foo"

    def test_separator_multiple_spaces(self):
        # "foo    bar" with separator="--"
        assert slugify("foo    bar", separator="--") == "foo--bar"

    def test_separator_special_char(self):
        # "foo bar" with separator="*"
        assert slugify("foo bar", separator="*") == "foo*bar"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should handle valid unicode input, but not bytes
        with pytest.raises(TypeError):
            slugify(b"foo bar")  # type: ignore

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)  # type: ignore

    def test_ignore_is_int(self):
        # Should treat as list of characters (int is not iterable)
        with pytest.raises(TypeError):
            slugify("foo", ignore=1)  # type: ignore

class TestSlugifySeparatorRules:
    def test_separator_removed_from_output(self):
        # Separator is not duplicated
        assert slugify("foo   bar", separator="-") == "foo-bar"

    def test_separator_not_alphanumeric(self):
        # Separator is a non-alphanumeric character
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_is_alphanumeric(self):
        # Separator is "x"
        assert slugify("foo bar", separator="x") == "fooxbar"

    def test_separator_is_empty(self):
        # No separator, words are joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

class TestSlugifyComplex:
    def test_mixed_language_and_ignore(self):
        # "你好, world!" with ignore="你"
        assert slugify("你好, world!", ignore="你") == "你hao-world"

    def test_mixed_language_and_truncate(self):
        # "你好 世界 hello" with truncate=10
        # "nihao-shijie-hello" -> "nihao-shijie"
        assert slugify("你好 世界 hello", truncate=12) == "nihao-shijie"

    def test_mixed_language_and_separator(self):
        # "你好 世界 hello" with separator="_"
        assert slugify("你好 世界 hello", separator="_") == "nihao_shijie_hello"

    def test_mixed_language_and_case(self):
        # "你好 世界" with lowercase=False
        assert slugify("你好 世界", lowercase=False) == "NiHao-ShiJie"