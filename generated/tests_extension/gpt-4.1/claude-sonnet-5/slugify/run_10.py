# test_slugify.py

import pytest
import json
import os
from unittest import mock

import implementation
from implementation import slugify

@pytest.fixture(autouse=True)
def mock_slugify_data_json(tmp_path, monkeypatch):
    # Provide a minimal transliteration mapping for tests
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
    data_path.write_text(json.dumps(translit_data), encoding="utf-8")
    monkeypatch.setattr(implementation, "__file__", str(tmp_path / "implementation.py"))
    # Clear the lru_cache so the new file is loaded
    implementation._load_transliteration_data.cache_clear()
    yield
    implementation._load_transliteration_data.cache_clear()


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
        # "call-me" is 7, "call-me-maybe" is 13, "call-me-may" is not a valid word boundary
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        # No word fits in 1 char
        assert slugify("foo bar", truncate=1) is None

    def test_ascii_truncate_one_word_fits(self):
        assert slugify("foo bar", truncate=3) == "foo"

    def test_ascii_truncate_separator_longer(self):
        # Separator is longer than word
        assert slugify("foo bar", separator="***", truncate=6) == "foo"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_spaces_and_punctuation(self):
        assert slugify("  foo,   bar!  ") == "foo-bar"

    def test_separator_with_spaces(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_empty_string(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_lowercase_false_with_punctuation(self):
        assert slugify("FOO, BAR!", lowercase=False) == "FOO-BAR"

    def test_lowercase_true_with_ignore(self):
        assert slugify("FOO, BAR!", ignore="O") == "fOo-bar"

    def test_ignore_as_list(self):
        assert slugify("FOO, BAR!", ignore=["O", "B"]) == "fOo-BaR"

    def test_ignore_as_list_of_strings(self):
        assert slugify("FOO, BAR!", ignore=["OB"]) == "fOOB-ar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration_basic(self):
        # "你好" => "NiHao" (from mock), then lowercased and joined
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" (from mock), then lowercased and joined
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" => "NiHao ShiJie" (comma removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_ignore_list(self):
        # ignore ["你", "好"] => "你好 ShiJie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignore_str(self):
        # ignore "你" => "你hao-shijie"
        assert slugify("你好，世界", ignore="你") == "你hao-shijie"

    def test_unicode_with_ignore_and_lowercase_false(self):
        # ignore ["你", "好"], lowercase=False
        assert slugify("你好，世界", ignore=["你", "好"], lowercase=False) == "你好-ShiJie"

    def test_unicode_with_truncate(self):
        # "你好 世界" => "nihao-shijie", truncate=5 => "nihao"
        assert slugify("你好 世界", truncate=5) == "nihao"

    def test_unicode_with_truncate_too_small(self):
        # "你好 世界" => "nihao-shijie", truncate=2 => None
        assert slugify("你好 世界", truncate=2) is None

    def test_unicode_with_non_ascii_latin(self):
        # "Café" => "Cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_multiple_ignored_chars(self):
        # ignore "你界" => "你hao-shi界"
        assert slugify("你好，世界", ignore="你界") == "你hao-shi界"

    def test_unicode_with_ignore_and_separator(self):
        # ignore "你", separator="_" => "你hao_shijie"
        assert slugify("你好 世界", ignore="你", separator="_") == "你hao_shijie"

    def test_unicode_with_ignore_and_truncate(self):
        # ignore "你", "你好-shijie" => "你hao-shijie", truncate=5 => "你hao"
        assert slugify("你好 世界", ignore="你", truncate=5) == "你hao"

    def test_unicode_with_ignore_and_truncate_too_small(self):
        # ignore "你", "你hao-shijie", truncate=2 => None
        assert slugify("你好 世界", ignore="你", truncate=2) is None

    def test_unicode_with_deeply_nested_ignore(self):
        # ignore ["你", "好", "Shi"], "你好，世界" => "你好-shijie", but "Shi" is not a char, so only "你", "好" are ignored
        assert slugify("你好，世界", ignore=["你", "好", "Shi"]) == "你好-shijie"


class TestSlugifyInputValidation:
    def test_non_str_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_invalid_type_dict(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore={"a": 1})

    def test_ignore_none(self):
        assert slugify("foo bar", ignore=None) == "foo-bar"

    def test_ignore_empty_string(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

    def test_ignore_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_separator_non_ascii(self):
        # Separator is non-ascii, but allowed
        assert slugify("foo bar", separator="—") == "foo—bar"

    def test_separator_long(self):
        assert slugify("foo bar baz", separator="___") == "foo___bar___baz"

    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # Negative truncate is treated as no words fitting
        assert slugify("foo bar", truncate=-1) is None

    def test_truncate_none(self):
        assert slugify("foo bar", truncate=None) == "foo-bar"

    def test_separator_and_truncate(self):
        # "foo bar baz", separator="--", truncate=9: "foo--bar" (7+2)
        assert slugify("foo bar baz", separator="--", truncate=9) == "foo--bar"

    def test_separator_and_truncate_exact(self):
        # "foo bar baz", separator="--", truncate=13: "foo--bar--baz"
        assert slugify("foo bar baz", separator="--", truncate=13) == "foo--bar--baz"

    def test_separator_and_truncate_too_small(self):
        # "foo bar baz", separator="--", truncate=2: None
        assert slugify("foo bar baz", separator="--", truncate=2) is None

    def test_separator_and_truncate_one_word(self):
        # "foo bar baz", separator="--", truncate=3: "foo"
        assert slugify("foo bar baz", separator="--", truncate=3) == "foo"

    def test_separator_and_truncate_separator_longer_than_word(self):
        # "foo bar", separator="***", truncate=6: "foo"
        assert slugify("foo bar", separator="***", truncate=6) == "foo"