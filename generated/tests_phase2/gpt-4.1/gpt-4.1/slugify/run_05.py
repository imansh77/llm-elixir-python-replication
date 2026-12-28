# test_slugify.py

import os
import json
import tempfile
import shutil
import sys
import pytest

from unittest import mock

import builtins

# Patch the module import to ensure slugify loads our test transliteration map
@pytest.fixture(autouse=True, scope="module")
def slugify_data_json(tmp_path_factory):
    # Minimal transliteration map for tests
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
    }
    tmp_dir = tmp_path_factory.mktemp("slugify_data")
    data_path = tmp_dir / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch __file__ in implementation to point to tmp_dir
    orig_sys_path = sys.path[:]
    sys.path.insert(0, str(tmp_dir))
    orig_cwd = os.getcwd()
    os.chdir(str(tmp_dir))
    yield data_path
    os.chdir(orig_cwd)
    sys.path = orig_sys_path

@pytest.fixture(autouse=True)
def reload_slugify_module(slugify_data_json):
    # Remove implementation from sys.modules so it reloads with our test data
    if "implementation" in sys.modules:
        del sys.modules["implementation"]

class TestSlugifyBasic:
    @pytest.mark.parametrize(
        "input_str,expected",
        [
            ("Hello, World!", "hello-world"),
            ("Madam, I'm Adam", "madam-i-m-adam"),
            ("", None),
            ("!!!", None),
            ("  foo   bar  ", "foo-bar"),
            ("foo", "foo"),
            ("foo_bar", "foo-bar"),
            ("foo-bar", "foo-bar"),
            ("foo--bar", "foo-bar"),
            ("foo   bar---baz", "foo-bar-baz"),
        ]
    )
    def test_basic_cases(self, input_str, expected):
        from implementation import slugify
        assert slugify(input_str) == expected

    def test_separator_empty_string(self):
        from implementation import slugify
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_separator_custom(self):
        from implementation import slugify
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_strip_and_collapse(self):
        from implementation import slugify
        # Leading/trailing/repeated separators are collapsed/stripped
        assert slugify("foo   bar", separator="--") == "foo--bar"
        assert slugify("  foo   bar  ", separator="--") == "foo--bar"
        assert slugify("--foo--bar--", separator="--") == "foo--bar"

    def test_lowercase_false(self):
        from implementation import slugify
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        from implementation import slugify
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        from implementation import slugify
        # "call-me-maybe" is 13, "call-me" is 7, "call" is 4
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=4) == "call"
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_too_small(self):
        from implementation import slugify
        # No word fits in 2 chars
        assert slugify("Call me maybe", truncate=2) is None
        # Only "a" fits
        assert slugify("a b c", truncate=1) == "a"

    def test_truncate_invalid(self):
        from implementation import slugify
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="bad")

    def test_separator_invalid(self):
        from implementation import slugify
        with pytest.raises(ValueError):
            slugify("foo", separator="")
        with pytest.raises(ValueError):
            slugify("foo", separator=123)

    def test_input_type_invalid(self):
        from implementation import slugify
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify(None)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        from implementation import slugify
        # "你好" => "ni-hao" (using test translit map)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        from implementation import slugify
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        from implementation import slugify
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignore(self):
        from implementation import slugify
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignore_str(self):
        from implementation import slugify
        # ignore as str
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignore_invalid(self):
        from implementation import slugify
        with pytest.raises(TypeError):
            slugify("你好", ignore=123)

    def test_unicode_with_accent(self):
        from implementation import slugify
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        from implementation import slugify
        # "für" => "fur"
        assert slugify("für") == "fur"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        from implementation import slugify
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list(self):
        from implementation import slugify
        # Ignore both comma and exclamation
        assert slugify("foo,bar!baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_and_separator(self):
        from implementation import slugify
        # Ignore dash, so it is preserved
        assert slugify("foo-bar baz", ignore="-") == "foo-bar-baz"

    def test_ignore_and_truncate(self):
        from implementation import slugify
        # Ignore comma, truncate to 7: "foo,bar"
        assert slugify("foo,bar baz", ignore=",", truncate=7) == "foo,bar"

class TestSlugifyWhitespaceAndPunctuation:
    def test_leading_trailing_whitespace(self):
        from implementation import slugify
        assert slugify("   foo bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        from implementation import slugify
        assert slugify("foo    bar") == "foo-bar"

    def test_only_whitespace(self):
        from implementation import slugify
        assert slugify("    ") is None

    def test_only_punctuation(self):
        from implementation import slugify
        assert slugify("!!!") is None

    def test_mixed_punctuation_and_whitespace(self):
        from implementation import slugify
        assert slugify("  !!!  ") is None

class TestSlugifyEdgeCases:
    def test_separator_only_slug(self):
        from implementation import slugify
        # Input that would result in only separators
        assert slugify("---") is None

    def test_slug_with_all_ignored(self):
        from implementation import slugify
        # All chars are ignored, so slug is just those chars
        assert slugify("!!!", ignore=["!", "?"]) == "!!!"

    def test_slug_with_ignored_and_no_alphanum(self):
        from implementation import slugify
        # Only ignored chars, should return them
        assert slugify("!!!", ignore="!") == "!!!"

    def test_slug_with_ignored_and_separator(self):
        from implementation import slugify
        # Only ignored chars, separator should not be inserted
        assert slugify("!!!", ignore="!", separator="--") == "!!!"

    def test_slug_with_ignored_and_truncate(self):
        from implementation import slugify
        # Only ignored chars, truncate applies
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_slug_with_ignored_and_truncate_zero(self):
        from implementation import slugify
        # Only ignored chars, truncate too small
        assert slugify("!!!", ignore="!", truncate=0) is None

class TestSlugifyNormalization:
    def test_nfkc_normalization(self):
        from implementation import slugify
        # Fullwidth "ＡＢＣ" (U+FF21, U+FF22, U+FF23) should normalize to "ABC"
        assert slugify("ＡＢＣ") == "abc"

    def test_combining_marks(self):
        from implementation import slugify
        # "e\u0301" (e + combining acute) should normalize to "e"
        assert slugify("Cafe\u0301") == "cafe"

class TestSlugifyIntegration:
    def test_mixed_language_and_options(self):
        from implementation import slugify
        # "你好, Café!" with ignore and custom separator
        assert slugify("你好, Café!", ignore=["你", ","], separator="_", lowercase=False) == "你_Hao_Cafe"

    def test_long_input_truncate(self):
        from implementation import slugify
        # Long input, truncate in the middle of a word
        s = "foo bar baz quux"
        # "foo-bar-baz-quux" is 15, "foo-bar-baz" is 11
        assert slugify(s, truncate=11) == "foo-bar-baz"
        assert slugify(s, truncate=15) == "foo-bar-baz-quux"

    def test_long_input_truncate_word_boundary(self):
        from implementation import slugify
        # Truncate so that last word would not fit
        s = "alpha beta gamma"
        # "alpha-beta" is 10, "alpha-beta-gamma" is 16
        assert slugify(s, truncate=12) == "alpha-beta"

    def test_ignore_and_unicode(self):
        from implementation import slugify
        # Ignore "你", so it is preserved, rest transliterated
        assert slugify("你好", ignore="你") == "你-hao"