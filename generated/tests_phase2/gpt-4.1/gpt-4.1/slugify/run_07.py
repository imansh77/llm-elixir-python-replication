# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the temp directory and patches __file__ to point to it.
    """
    # Example transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "25243": "Test",    # 夹 (arbitrary for test)
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)

    # Patch __file__ in the implementation module to point to tmp_path
    import implementation
    monkeypatch.setattr(implementation, "__file__", str(tmp_path / "implementation.py"))
    # Patch open to always open our slugify_data.json for the transliteration map
    monkeypatch.setattr(
        implementation,
        "_load_transliteration_map",
        lambda: translit_map
    )
    # Force reload of transliteration map
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", translit_map)
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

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

    def test_type_error_on_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignore(self):
        # Ignore "你" and "好", transliterate 世 (19990) -> Shi, 界 (30028) -> Jie
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignore_str(self):
        # Ignore "你", transliterate 好 (22909) -> Hao
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_with_unmapped(self):
        # 夹 (25243) -> Test (from test map)
        assert slugify("夹") == "test"

    def test_unicode_with_combining_marks(self):
        # é (233) -> e
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü (252) -> u
        assert slugify("für") == "fur"

class TestSlugifyIgnoreOption:
    def test_ignore_punctuation(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list(self):
        # Ignore both comma and exclamation
        assert slugify("foo,bar!baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_non_string_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_empty_list(self):
        assert slugify("foo,bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_string(self):
        assert slugify("foo,bar", ignore="") == "foo-bar"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_one_word(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_truncate_non_integer(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate="ten")

    def test_truncate_with_separator(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_ignore(self):
        # "你" is ignored, "hao" is 3, separator is 1, total 4
        assert slugify("你好", ignore="你", truncate=4) == "你-hao"

class TestSlugifySeparatorAndCleanup:
    def test_repeated_separators(self):
        # Should not have repeated separators
        assert slugify("foo   bar   baz") == "foo-bar-baz"

    def test_leading_trailing_separators(self):
        # Should not have leading/trailing separators
        assert slugify("   foo bar   ") == "foo-bar"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it should be preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_with_alphanum(self):
        # Separator is alphanumeric, should still work
        assert slugify("foo bar", separator="x") == "fooxbar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All characters are ignored, should return them joined by separator
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All ignored, but truncate too small
        assert slugify("!!!", ignore="!", truncate=2) is None

    def test_no_valid_slug(self):
        # Only spaces and punctuation, nothing to slugify
        assert slugify("   ,,,   ") is None

    def test_only_separator(self):
        # Input is only the separator, should return None
        assert slugify("-", separator="-") is None

    def test_separator_and_ignored(self):
        # Separator is also in ignore, should not be stripped
        assert slugify("--", separator="-", ignore="-") == "--"