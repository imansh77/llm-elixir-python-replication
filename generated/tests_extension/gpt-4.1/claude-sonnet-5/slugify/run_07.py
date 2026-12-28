# test_slugify.py

import json
import os
import pytest
from unittest import mock

import implementation
from implementation import slugify

@pytest.fixture(autouse=True)
def mock_slugify_data_json(tmp_path, monkeypatch):
    """
    Automatically patch the slugify_data.json file for all tests.
    """
    # Example transliteration map for testing
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "8217": "",         # ’ (apostrophe)
    }
    data_path = tmp_path / "slugify_data.json"
    data_path.write_text(json.dumps(translit_map), encoding="utf-8")

    # Patch the path in the implementation to point to our temp file
    orig_abspath = os.path.abspath

    def fake_abspath(path):
        # Always return the tmp_path for __file__
        if path == __file__:
            return str(tmp_path / "implementation.py")
        return orig_abspath(path)

    monkeypatch.setattr(os.path, "abspath", fake_abspath)
    monkeypatch.setattr(implementation, "__file__", str(tmp_path / "implementation.py"))

    # Patch the lru_cache so it reloads for each test
    implementation._load_transliteration_map.cache_clear()

    yield

    # Clean up cache after test
    implementation._load_transliteration_map.cache_clear()


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=2) is None

    def test_truncate_zero(self):
        assert slugify("call me maybe", truncate=0) is None

    def test_truncate_negative_raises(self):
        with pytest.raises(ValueError):
            slugify("call me maybe", truncate=-1)

    def test_non_string_input_raises(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_unicode_ascii_equivalent(self):
        # é -> e, ü -> u
        assert slugify("Café Münchën") == "cafe-munchen"

    def test_unicode_with_transliteration_map(self):
        # 你 (20320): Ni, 好 (22909): Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_transliteration_and_ascii(self):
        # 你 (20320): Ni, é (233): e
        assert slugify("你é") == "ni-e"

    def test_unicode_with_punctuation(self):
        # 你 (20320): Ni, ，(65292): not in map, removed, 世 (19990): Shi, 界 (30028): Jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_ignore_string(self):
        # Ignore "你" and "好"
        assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"

    def test_ignore_list(self):
        # Ignore "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii(self):
        # Ignore "e"
        assert slugify("Café", ignore="e") == "café"

    def test_ignore_punctuation(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_and_separator(self):
        # Ignore "你", separator "_"
        assert slugify("你好 世界", ignore="你", separator="_") == "你_hao_shi_jie"

    def test_ignore_and_truncate(self):
        # Ignore "你", truncate to fit only "你_hao"
        assert slugify("你好 世界", ignore="你", separator="_", truncate=6) == "你_hao"

    def test_ignore_and_lowercase_false(self):
        # Ignore "你", keep case
        assert slugify("你好 世界", ignore="你", lowercase=False) == "你-Hao-Shi-Jie"

    def test_ignore_and_lowercase_true(self):
        # Ignore "你", lowercase
        assert slugify("你好 世界", ignore="你", lowercase=True) == "你-hao-shi-jie"

    def test_ignore_multiple_characters(self):
        # Ignore "你", "好", "世"
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好世-jie"

    def test_ignore_empty(self):
        # ignore=None should behave as default
        assert slugify("foo, bar", ignore=None) == "foo-bar"

    def test_ignore_empty_string(self):
        # ignore="" should behave as default
        assert slugify("foo, bar", ignore="") == "foo-bar"

    def test_separator_multi_character(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_and_truncate(self):
        # "foo--bar" is 8 chars, "foo--bar--baz" is 13, so truncate=10 yields "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=10) == "foo--bar"

    def test_separator_and_truncate_exact(self):
        # "foo--bar--baz" is 13 chars
        assert slugify("foo bar baz", separator="--", truncate=13) == "foo--bar--baz"

    def test_separator_and_truncate_too_small(self):
        # "foo" is 3, "foo--bar" is 8, so truncate=2 yields None
        assert slugify("foo bar", separator="--", truncate=2) is None

    def test_unicode_normalization(self):
        # "é" (233) -> "e" via map, "ü" (252) -> "u" via map
        assert slugify("Crème Brülée") == "creme-brulee"

    def test_unicode_with_ignored_punctuation(self):
        # Ignore apostrophe (8217)
        assert slugify("L’amour d’été", ignore=["’"]) == "lamour-dete"

    def test_unicode_with_ignored_ascii_apostrophe(self):
        # Ignore ASCII apostrophe
        assert slugify("Madam, I'm Adam", ignore="'") == "madam-im-adam"

    def test_unicode_with_ignored_ascii_and_unicode_apostrophe(self):
        # Ignore both ASCII and Unicode apostrophe
        assert slugify("Madam, I’m Adam", ignore=["'", "’"]) == "madam-im-adam"

    def test_unicode_with_ignored_non_alnum(self):
        # Ignore comma and exclamation
        assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

    def test_unicode_with_ignored_and_truncate(self):
        # Ignore "你", truncate to fit "你-hao"
        assert slugify("你好 世界", ignore="你", truncate=5) == "你-hao"

    def test_unicode_with_ignored_and_truncate_too_small(self):
        # Ignore "你", truncate=1, nothing fits
        assert slugify("你好 世界", ignore="你", truncate=1) is None

    def test_unicode_with_ignored_and_separator(self):
        # Ignore "你", separator="*", result: "你*hao*shi*jie"
        assert slugify("你好 世界", ignore="你", separator="*") == "你*hao*shi*jie"

    def test_unicode_with_ignored_and_separator_and_lowercase_false(self):
        # Ignore "你", separator="*", lowercase=False
        assert slugify("你好 世界", ignore="你", separator="*", lowercase=False) == "你*Hao*Shi*Jie"

    def test_unicode_with_ignored_and_separator_and_lowercase_true(self):
        # Ignore "你", separator="*", lowercase=True
        assert slugify("你好 世界", ignore="你", separator="*", lowercase=True) == "你*hao*shi*jie"

    def test_unicode_with_ignored_and_separator_and_truncate(self):
        # Ignore "你", separator="*", truncate=6, result: "你*hao"
        assert slugify("你好 世界", ignore="你", separator="*", truncate=6) == "你*hao"

    def test_unicode_with_ignored_and_separator_and_truncate_too_small(self):
        # Ignore "你", separator="*", truncate=1, result: None
        assert slugify("你好 世界", ignore="你", separator="*", truncate=1) is None

    def test_unicode_with_ignored_and_separator_and_truncate_exact(self):
        # Ignore "你", separator="*", truncate=11, result: "你*hao*shi*jie"
        assert slugify("你好 世界", ignore="你", separator="*", truncate=11) == "你*hao*shi*jie"

    def test_unicode_with_ignored_and_separator_and_truncate_over(self):
        # Ignore "你", separator="*", truncate=100, result: "你*hao*shi*jie"
        assert slugify("你好 世界", ignore="你", separator="*", truncate=100) == "你*hao*shi*jie"

    def test_unicode_with_ignored_and_separator_and_truncate_zero(self):
        # Ignore "你", separator="*", truncate=0, result: None
        assert slugify("你好 世界", ignore="你", separator="*", truncate=0) is None

    def test_unicode_with_ignored_and_separator_and_truncate_negative(self):
        # Ignore "你", separator="*", truncate=-1, raises ValueError
        with pytest.raises(ValueError):
            slugify("你好 世界", ignore="你", separator="*", truncate=-1)