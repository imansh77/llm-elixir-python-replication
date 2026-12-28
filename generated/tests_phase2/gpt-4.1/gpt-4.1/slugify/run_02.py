# test_slugify.py

import pytest
import json
import os
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "",         # ’ (apostrophe)
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the module's __file__ to the tmp_path so it loads our test map
    import implementation
    monkeypatch.setattr(implementation, "__file__", str(tmp_path / "implementation.py"))
    # Force reload of transliteration map
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", translit_data)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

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

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_separator_strip_leading_trailing(self):
        assert slugify("  foo  ") == "foo"
        assert slugify("  foo  ", separator="__") == "foo"

    def test_separator_repeated(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"

    def test_separator_invalid(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

        with pytest.raises(ValueError):
            slugify("foo", separator=123)  # type: ignore

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore "你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_list(self):
        # ignore ["你"] => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_with_non_transliterated(self):
        # "ü" (codepoint 252) => "u"
        assert slugify("für") == "fur"

    def test_unicode_with_accent(self):
        # "é" (codepoint 233) => "e"
        assert slugify("café") == "cafe"

    def test_unicode_with_apostrophe(self):
        # "’" (codepoint 8217) => removed
        assert slugify("l’année") == "lannee"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10 => "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "call-me-maybe" truncated to 4 => "call"
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # "call-me-maybe" truncated to 1 => None (no word fits)
        assert slugify("Call me maybe", truncate=1) is None

    def test_truncate_word_boundary(self):
        # "foo bar baz" truncated to 7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator(self):
        # "foo bar baz" with separator "__", truncated to 8 => "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

    def test_truncate_invalid(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="abc")  # type: ignore

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore "," => "hello,world"
        assert slugify("hello,world", ignore=",") == "hello,world"

    def test_ignore_list(self):
        # ignore ["'"] => "madam,i-m-adam"
        assert slugify("Madam, I'm Adam", ignore=["'"]) == "madamimadam"

    def test_ignore_multiple(self):
        # ignore [",", "!"] => "hello,world!"
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,world!"

    def test_ignore_non_ascii(self):
        # ignore ["你"] => "你-hao"
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)  # type: ignore

class TestSlugifyInputValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)  # type: ignore

    def test_separator_none(self):
        with pytest.raises(ValueError):
            slugify("foo", separator=None)  # type: ignore

    def test_ignore_none(self):
        # Should behave as normal
        assert slugify("foo bar", ignore=None) == "foo-bar"

class TestSlugifyOutputConstraints:
    def test_only_alphanum_and_separator(self):
        # All punctuation removed except separator
        assert slugify("a!@#b$c%^d&e*f(g)h") == "abcdefgh"

    def test_no_repeated_separators(self):
        # Multiple spaces/punctuation should not cause repeated separators
        assert slugify("foo   ,,,   bar") == "foo-bar"

    def test_strip_leading_trailing_separator(self):
        assert slugify("   foo   ") == "foo"
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_slug_none_if_no_valid(self):
        assert slugify("!!!") is None
        assert slugify("   ") is None

class TestSlugifyIntegration:
    def test_mixed_language_and_options(self):
        # "你好, café!" with ignore "你", separator "_", lowercase False, truncate 10
        # "你-hao-cafe" => "你_hao_cafe" => "你_hao"
        assert slugify("你好, café!", ignore="你", separator="_", lowercase=False, truncate=6) == "你_hao"

    def test_long_input(self):
        text = "The quick brown fox jumps over the lazy dog"
        assert slugify(text) == "the-quick-brown-fox-jumps-over-the-lazy-dog"

    def test_long_input_truncate(self):
        text = "The quick brown fox jumps over the lazy dog"
        # "the-quick-brown-fox-jumps-over-the-lazy-dog" truncated to 9 => "the-quick"
        assert slugify(text, truncate=9) == "the-quick"