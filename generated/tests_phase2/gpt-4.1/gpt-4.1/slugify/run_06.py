# test_slugify.py

import json
import os
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(tmp_path, monkeypatch):
    # Minimal transliteration map for test coverage
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "25240": "de",    # 的
    }
    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(translit_data), encoding="utf-8")

    # Patch the _TRANSLIT_MAP in the implementation module
    with mock.patch("implementation._TRANSLIT_MAP", translit_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_multi_char(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_empty_string_raises(self):
        with pytest.raises(ValueError):
            slugify("foo bar", separator="")

    def test_non_string_input_raises(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_only_punctuation_returns_none(self):
        assert slugify("!!!") is None

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_only_whitespace_returns_none(self):
        assert slugify("    ") is None

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao" (using translit map)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore "你"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_list(self):
        # ignore ["你", "好", "世"]
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好-jie"

    def test_unicode_with_combining_marks(self):
        # "é" (233) transliterated to "e"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "ü" (252) transliterated to "u"
        assert slugify("für") == "fur"
        # "ö" (246) transliterated to "o"
        assert slugify("schön") == "schon"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "call-me-maybe" truncated to 4: "call"
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_just_fits(self):
        # "call" fits in 4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_with_separator_length(self):
        # "foo-bar-baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo bar", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo bar", truncate="5")

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_multiple_punctuation(self):
        # ignore comma and exclamation
        assert slugify("foo, bar! baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_unicode(self):
        # ignore "你"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyAllowedCharacters:
    def test_only_alphanum_and_separator(self):
        # All non-alphanum and not separator removed
        assert slugify("foo@#bar$%^baz") == "foobarbaz"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it is preserved
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_separator_multi_char_and_ignore(self):
        # Multi-char separator and ignore
        assert slugify("foo--bar", separator="--", ignore="-") == "foo--bar"

class TestSlugifySeparatorCleanup:
    def test_repeated_separators(self):
        # Should collapse repeated separators
        assert slugify("foo   bar   baz") == "foo-bar-baz"

    def test_leading_trailing_separators(self):
        # Should strip leading/trailing separators
        assert slugify("   foo bar   ") == "foo-bar"

    def test_separator_in_word(self):
        # Separator in word should not be removed if in ignore
        assert slugify("foo-bar", ignore="-") == "foo-bar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, should return the ignored string
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_all_ignored_and_truncate_none_fit(self):
        # All input is ignored, but truncate too small for any
        assert slugify("!!!", ignore="!", truncate=0) is None

    def test_ignore_and_separator_overlap(self):
        # Separator is also in ignore
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap_multi(self):
        # Multi-char separator, one char in ignore
        assert slugify("foo--bar", separator="--", ignore="-") == "foo--bar"