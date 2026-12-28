# test_slugify.py

import pytest
import unicodedata
import json
from unittest import mock
from pathlib import Path

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, tmp_path):
    # Provide a minimal slugify_data.json for all tests
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "25240": "de",    # 的
        "8217": "'",      # ’
    }
    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(translit_map), encoding="utf-8")

    # Patch os.path.dirname(__file__) to tmp_path
    import implementation
    monkeypatch.setattr(implementation, "_load_transliteration_map", lambda: translit_map)
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", translit_map)
    yield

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

    def test_separator_empty_string(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator="")

    def test_separator_non_string(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator=123)

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (20320, 22909) -> Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" -> "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320,22909,65292,19990,30028)
        # 65292 is '，' (Chinese comma), should be removed
        # 19990: Shi, 30028: Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters_str(self):
        # ignore "你" and "好"
        assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"

    def test_unicode_with_ignored_characters_list(self):
        # ignore ["你", "好"]
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_combining_marks(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ö (246) -> o
        assert slugify("Schrödinger") == "schrodinger"

    def test_unicode_with_umlaut_and_ignore(self):
        # ü (252) -> u, but if ignored, should remain ü
        assert slugify("für", ignore="ü") == "fur"  # ü is not in ignore, so transliterated
        assert slugify("für", ignore=["ü"]) == "für"  # ü is preserved

    def test_unicode_with_non_transliterated_char(self):
        # Character not in translit map, e.g. emoji, should be removed
        assert slugify("foo😀bar") == "foo-bar"

class TestSlugifyIgnoreOption:
    def test_ignore_str_preserves_char(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list_preserves_chars(self):
        # ignore comma and exclamation
        assert slugify("foo, bar! baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_empty_string(self):
        assert slugify("foo, bar", ignore="") == "foo-bar"

    def test_ignore_empty_list(self):
        assert slugify("foo, bar", ignore=[]) == "foo-bar"

    def test_ignore_combining_mark(self):
        # é (233) -> e, but if 'é' is ignored, should remain
        assert slugify("Café", ignore="é") == "café"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_one_word(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # No word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=-1)

    def test_truncate_non_int(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate="ten")

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz", truncate=7, should fit "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo_bar_baz", truncate=7, should fit "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is in ignore, should return the input (if not empty)
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_but_empty_after_cleanup(self):
        # All input is ignored but after cleanup, nothing remains
        assert slugify("   ", ignore=" ") is None

    def test_strip_leading_trailing_separator(self):
        # Should not have leading/trailing separator
        assert slugify("  foo  ") == "foo"
        assert slugify("  foo bar  ") == "foo-bar"

    def test_multiple_separators(self):
        # Should not have repeated separators
        assert slugify("foo   bar   baz") == "foo-bar-baz"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it should still be used as separator
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_and_truncate(self):
        # "foo, bar, baz", ignore=",", truncate=7 -> "foo,bar"
        assert slugify("foo, bar, baz", ignore=",", truncate=7) == "foo,bar"

    def test_ignore_unicode(self):
        # ignore "你"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_and_lowercase_false(self):
        assert slugify("Foo,Bar", ignore=",", lowercase=False) == "Foo,Bar"

class TestSlugifyOutputType:
    def test_returns_str(self):
        result = slugify("foo bar")
        assert isinstance(result, str)

    def test_returns_none_for_invalid(self):
        assert slugify("!!!") is None
        assert slugify("") is None

class TestSlugifyNormalization:
    def test_nfkc_normalization(self):
        # Fullwidth Latin: Ｆｏｏ　Ｂａｒ (U+FF26 etc.)
        fullwidth = "Ｆｏｏ　Ｂａｒ"
        assert slugify(fullwidth) == "foo-bar"

    def test_nfkd_removes_accents(self):
        # é (233) -> e
        assert slugify("résumé") == "resume"

    def test_nfkd_with_ignore(self):
        # If 'é' is ignored, it should remain
        assert slugify("résumé", ignore="é") == "résumé"