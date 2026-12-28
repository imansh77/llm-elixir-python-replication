# test_slugify.py

import pytest
import json
import os
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, tmp_path):
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "'",        # ’
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch os.path.dirname to return tmp_path
    monkeypatch.setattr(os.path, "dirname", lambda _: str(tmp_path))
    # Patch open to only allow opening our slugify_data.json
    orig_open = builtins.open

    def open_patch(file, *args, **kwargs):
        if file == str(data_file):
            return orig_open(file, *args, **kwargs)
        return orig_open(file, *args, **kwargs)
    monkeypatch.setattr(builtins, "open", open_patch)
    # Force reload of transliteration map in implementation
    import importlib
    import implementation
    importlib.reload(implementation)
    yield
    # No cleanup needed; tmp_path is auto-removed

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_whitespace(self):
        assert slugify("    ") is None

    def test_separator_strip_and_collapse(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"
        assert slugify("foo----bar", separator="-") == "foo-bar"

    def test_separator_must_be_nonempty(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好, world!" -> "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320, 22909, 19990, 30028)
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accent(self):
        # "Café" (233) -> "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" (252) -> "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_apostrophe(self):
        # "l’année" (8217, 233) -> "lannee"
        assert slugify("l’année") == "lannee"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char_str(self):
        # Ignore "你"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_list_of_chars(self):
        # Ignore ["你", "好"]
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_unicode_char(self):
        # Ignore "界"
        assert slugify("你好，世界", ignore=["界"]) == "ni-hao-shi-界"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_to_one_word(self):
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_too_small(self):
        # No word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="abc")

class TestSlugifyAllowedCharacters:
    def test_only_alphanum_and_separator(self):
        # All punctuation removed except separator
        assert slugify("a!@#b$c%^d&e*f(g)h", separator="_") == "a_b_c_d_e_f_g_h"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it should be preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap(self):
        # If ignore contains separator, both are allowed
        assert slugify("foo-bar", separator="-", ignore=["-"]) == "foo-bar"

class TestSlugifyEdgeCases:
    def test_mixed_language(self):
        # "你好 world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_mixed_language_with_ignore(self):
        # Ignore "你", expect "你-hao-world"
        assert slugify("你好 world", ignore="你") == "你-hao-world"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_strip_leading_trailing(self):
        assert slugify("  foo  ", separator="--") == "foo"

    def test_slug_all_removed(self):
        # All chars removed, returns None
        assert slugify("!!!", separator="-") is None

    def test_slug_with_numbers(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_slug_with_numbers_and_unicode(self):
        # "你好 123" -> "ni-hao-123"
        assert slugify("你好 123") == "ni-hao-123"