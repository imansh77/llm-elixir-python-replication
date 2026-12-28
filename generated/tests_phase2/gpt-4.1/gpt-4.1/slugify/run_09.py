# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(tmp_path, monkeypatch):
    """
    Patch the transliteration map to a controlled test file for deterministic tests.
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
        "8217": "",         # ’ (apostrophe)
    }
    slugify_data_path = tmp_path / "slugify_data.json"
    with open(slugify_data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)

    # Patch os.path.dirname(__file__) to tmp_path and reload _TRANSLIT_MAP
    module = __import__("implementation")
    monkeypatch.setattr(module, "__file__", str(tmp_path / "implementation.py"))
    # Force reload of transliteration map
    monkeypatch.setattr(module, "_TRANSLIT_MAP", translit_data)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_separator_strip(self):
        # Should not have leading/trailing separators
        assert slugify("  foo  ") == "foo"
        assert slugify("  foo  ", separator="__") == "foo"

    def test_separator_in_word(self):
        # Separator in word should be removed
        assert slugify("foo-bar", separator="-") == "foo-bar"
        assert slugify("foo-bar", separator="bar") == "foobar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_latin_diacritics(self):
        # é -> e, ü -> u, ö -> o, ñ -> n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_with_transliteration_map(self):
        # 你 (20320): Ni, 好 (22909): Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_mixed_ascii(self):
        # 你好, world!
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_ignored_characters(self):
        # Ignore 你 and 好, transliterate 世 (19990): Shi, 界 (30028): Jie
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_list(self):
        # ignore as list
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_punctuation_and_ignore(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_unicode_with_no_valid_slug(self):
        # Only ignored chars, but not alphanumeric
        assert slugify("，", ignore="，") is None

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" is 13, truncate to 13
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        # "call-me-maybe" is 13, truncate to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_one_word(self):
        # "call" fits in 4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # No word fits in 2
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_with_separator(self):
        # "foo-bar-baz", truncate=7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo__bar__baz", truncate=8: "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

    def test_truncate_with_ignored_characters(self):
        # "你好-shi-jie", truncate=5: "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="abc")

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # Ignore apostrophe (8217)
        assert slugify("I'm lovin’ it", ignore="’") == "im-lovin’-it"

    def test_ignore_multiple(self):
        # Ignore both apostrophe and comma
        assert slugify("I'm, Adam", ignore=["'", ","]) == "im,-adam"

    def test_ignore_nonexistent(self):
        # Ignore char not present: should have no effect
        assert slugify("foo bar", ignore="x") == "foo-bar"

    def test_ignore_separator(self):
        # Ignore separator char, should not be removed from words
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_list_type(self):
        # ignore as list of single chars
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyInputValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")
        with pytest.raises(ValueError):
            slugify("foo", separator=123)

    def test_separator_is_space(self):
        # Should work, but output will have spaces
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

class TestSlugifyEdgeCases:
    def test_mixed_language(self):
        # "你好" (ni-hao), "café" (cafe), "world"
        assert slugify("你好 café world!") == "ni-hao-cafe-world"

    def test_repeated_separators(self):
        # Should not produce double separators
        assert slugify("foo   bar---baz") == "foo-bar-baz"

    def test_all_ignored(self):
        # All chars ignored, but not alphanumeric
        assert slugify("!!!", ignore="!") is None

    def test_all_ignored_but_one(self):
        # Only one valid char
        assert slugify("!!!a!!!", ignore="!") == "a"

    def test_strip_separator(self):
        # Leading/trailing separator should be stripped
        assert slugify("  foo  ", separator="-") == "foo"
        assert slugify("  foo  ", separator="__") == "foo"

    def test_separator_in_word_and_ignored(self):
        # Separator in word, but ignored, so preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"