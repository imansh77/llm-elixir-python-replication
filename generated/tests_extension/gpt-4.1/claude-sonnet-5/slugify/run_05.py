# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_map(tmp_path, monkeypatch):
    """
    Fixture to create a temporary slugify_data.json file and patch the
    _TRANSLITERATION_MAP in the implementation module.
    """
    # Example transliteration data for testing
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "25240": "de",      # 的
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)

    # Patch the data file location in the implementation module
    import implementation
    monkeypatch.setattr(
        implementation,
        "_TRANSLITERATION_MAP",
        translit_data
    )
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_zero(self):
        assert slugify("Call me maybe", truncate=0) is None

    def test_ascii_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("Call me maybe", truncate=-1)

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_with_numbers(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_ascii_with_ignored_characters(self):
        assert slugify("foo@bar#baz", ignore="@#") == "foo@bar#baz"

    def test_ascii_with_ignored_list(self):
        assert slugify("foo@bar#baz", ignore=["@", "#"]) == "foo@bar#baz"

    def test_ascii_with_ignored_list_of_strings(self):
        assert slugify("foo@bar#baz", ignore=["@#", "b"]) == "foo@#bar#baz"

    def test_ascii_with_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ascii_with_invalid_ignore_list_item(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=["a", 1])

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好 (Ni Hao) should become "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_separator(self):
        assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_with_ignored_characters(self):
        # Ignore "你" and "好", transliterate the rest
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # Ignore "你", transliterate the rest
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_non_transliteratable(self):
        # "的" is mapped to "de" in the test translit map
        assert slugify("世界的", separator="") == "shijiede"

    def test_unicode_with_diacritics(self):
        # é -> e, ü -> u, ö -> o (from translit map)
        assert slugify("Café für Löwe") == "cafe-fur-lowe"

    def test_unicode_with_diacritics_and_ignore(self):
        # Ignore "é", "ü", "ö"
        assert slugify("Café für Löwe", ignore=["é", "ü", "ö"]) == "café-für-löwe"

    def test_unicode_with_mixed_ignore(self):
        # Ignore "你" and "界"
        assert slugify("你好，世界", ignore=["你", "界"]) == "你-hao-shi-界"

    def test_unicode_with_truncate(self):
        # "ni-hao-shi-jie" (length 13), truncate=8 should yield "ni-hao"
        assert slugify("你好世界", truncate=8) == "ni-hao"

    def test_unicode_with_truncate_exact(self):
        # "ni-hao-shi-jie" (length 13), truncate=13 should yield full slug
        assert slugify("你好世界", truncate=13) == "ni-hao-shi-jie"

    def test_unicode_with_truncate_too_small(self):
        # Each word is at least 2 chars, truncate=1 yields None
        assert slugify("你好世界", truncate=1) is None

    def test_unicode_with_only_ignored(self):
        # All chars ignored, should return the joined ignored chars
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_unicode_with_only_ignored_and_separator(self):
        # All chars ignored, separator should not be inserted
        assert slugify("你好", ignore="你好", separator="_") == "你好"

    def test_unicode_with_only_punctuation(self):
        assert slugify("，。！？") is None

class TestSlugifyInputValidation:
    def test_non_str_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_is_int(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=1)

    def test_ignore_list_contains_non_str(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=["a", 2])

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-5)

class TestSlugifySeparator:
    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_empty_string(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_non_ascii(self):
        assert slugify("foo bar baz", separator="★") == "foo★bar★baz"

    def test_separator_with_ignored_separator(self):
        # If separator is in ignore, it should still be used as separator
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_invalid_chars(self):
        assert slugify("!!!@@@###") is None

    def test_only_whitespace(self):
        assert slugify("     ") is None

    def test_mixed_valid_and_invalid(self):
        assert slugify("foo!!!bar") == "foo-bar"

    def test_leading_trailing_separator(self):
        # Should not have leading/trailing separator
        assert slugify("  foo  bar  ") == "foo-bar"

    def test_repeated_separator(self):
        # Should not have repeated separators
        assert slugify("foo   bar   baz") == "foo-bar-baz"

    def test_ignore_removes_separator(self):
        # If separator is empty, words are joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_ignore_preserves_punctuation(self):
        assert slugify("foo@bar#baz", ignore="@#") == "foo@bar#baz"

    def test_ignore_preserves_unicode(self):
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_preserves_unicode_and_ascii(self):
        assert slugify("你好abc", ignore="你a") == "你-hao-b-c"

    def test_ignore_with_separator_in_ignore(self):
        # Separator in ignore should not affect joining
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"