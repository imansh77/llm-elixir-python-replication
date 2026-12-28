# test_slugify.py

import json
import os
import tempfile
import pytest
from pathlib import Path
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "252": "u",       # ü
        "8217": "'",      # ’
    }
    # Write to slugify_data.json in the same directory as implementation.py
    impl_dir = Path(__import__("implementation").__file__).parent
    data_path = impl_dir / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    # Cleanup
    try:
        os.remove(data_path)
    except FileNotFoundError:
        pass

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_short(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_one_word_fits(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_zero(self):
        assert slugify("call me maybe", truncate=0) is None

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao" (using translit_map)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # ignore "你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_combining_diacritics(self):
        # "Café" (é -> e) => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" (ü -> u) => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_ignored(self):
        # ignore ["你", "好", "世"] => "你好世-jie"
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好世-jie"

class TestSlugifyIgnoreOption:
    def test_ignore_punctuation(self):
        # ignore "'" should preserve apostrophe
        assert slugify("rock'n'roll", ignore="'") == "rock'n'roll"

    def test_ignore_multiple_punctuation(self):
        # ignore ["'", ","] should preserve both
        assert slugify("foo, bar's", ignore=["'", ","]) == "foo,-bar's"

    def test_ignore_separator_char(self):
        # ignore "-" should allow hyphens in output
        assert slugify("foo-bar baz", ignore="-") == "foo-bar-baz"

    def test_ignore_nonexistent_char(self):
        # ignore "x" (not present) should have no effect
        assert slugify("foo bar", ignore="x") == "foo-bar"

    def test_ignore_unicode_char(self):
        # ignore "ü" in "für" should preserve "ü"
        assert slugify("für", ignore="ü") == "für"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input chars are ignored, should return them joined by separator
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All ignored, but truncate too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_all_ignored_and_truncate_zero(self):
        assert slugify("!!!", ignore="!", truncate=0) is None

    def test_separator_is_ignored_char(self):
        # If separator is also in ignore, should not collapse it away
        assert slugify("foo--bar", separator="-", ignore="-") == "foo--bar"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_leading_trailing(self):
        assert slugify("  foo  ", separator="_") == "foo"

    def test_separator_collapse_duplicates(self):
        assert slugify("foo   bar", separator="*") == "foo*bar"

    def test_truncate_with_separator(self):
        # "foo bar baz", truncate=7, should fit "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_ignored(self):
        # "foo! bar!", ignore="!", truncate=7, should fit "foo!-bar!"
        assert slugify("foo! bar!", ignore="!", truncate=7) == "foo!-bar!"

    def test_truncate_with_no_word_fitting(self):
        # "longword", truncate=3, no word fits
        assert slugify("longword", truncate=3) is None

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should handle valid unicode input, not bytes
        with pytest.raises(TypeError):
            slugify(b"hello world")  # type: ignore

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)  # type: ignore

    def test_ignore_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_str(self):
        assert slugify("foo bar", ignore="") == "foo-bar"