# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    # Prepare a minimal slugify_data.json for all tests
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
        "8217": "",       # ’ (apostrophe)
    }
    file_path = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    # Patch the working directory so the implementation loads this file
    old_cwd = os.getcwd()
    os.chdir(str(file_path.parent))
    yield
    os.chdir(old_cwd)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_is_space(self):
        assert slugify("foo bar", separator=" ") == "foo bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao" (using test data mapping)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accents(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_tilde(self):
        # "niño" => "nino"
        assert slugify("niño") == "nino"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # Ignore "你", so it is preserved
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_list(self):
        # Ignore both "你" and "好"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self):
        # Ignore comma, so it is preserved
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_unicode_and_ascii(self):
        # Ignore "你" and "o"
        assert slugify("你好, foo", ignore=["你", "o"]) == "你-hao-foo"

    def test_ignore_separator_char(self):
        # Ignore "-" so it is preserved even if used as separator
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_with_custom_separator(self):
        # Ignore "你", use "_" as separator
        assert slugify("你好 世界", separator="_", ignore="你") == "你_hao_shi_jie"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "call-me-maybe" truncated to 4: "call"
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # "call-me-maybe" truncated to 2: None (no word fits)
        assert slugify("Call me maybe", truncate=2) is None

    def test_truncate_with_separator(self):
        # "foo bar baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_ignored_chars(self):
        # "你好，世界" with ignore "你", truncate=3: "你"
        assert slugify("你好，世界", ignore="你", truncate=3) == "你"

    def test_truncate_with_custom_separator(self):
        # "foo bar baz" with separator "_", truncate=7: "foo_bar"
        assert slugify("foo bar baz", separator="_", truncate=7) == "foo_bar"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, so slug is the input
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate is 1, so only one "!"
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_separator_in_input(self):
        # Input contains separator, should not duplicate
        assert slugify("foo--bar", separator="-") == "foo-bar"

    def test_separator_is_alphanumeric(self):
        # Separator is "a", so "foo bar" => "foaabar"
        assert slugify("foo bar", separator="a") == "foaabar"

    def test_ignore_and_separator_overlap(self):
        # Ignore "_" and use "_" as separator
        assert slugify("foo_bar baz", separator="_", ignore="_") == "foo_bar_baz"

    def test_unicode_and_punctuation(self):
        # "你好!!!" => "ni-hao"
        assert slugify("你好!!!") == "ni-hao"

    def test_unicode_only_ignored(self):
        # "你好" with ignore both, returns "你好"
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_unicode_only_ignored_and_truncate(self):
        # "你好" with ignore both, truncate=1, returns None
        assert slugify("你好", ignore=["你", "好"], truncate=1) is None

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # Should handle valid UTF-8 input
        assert slugify("Café 你好") == "cafe-ni-hao"

    def test_strip_nonword(self):
        # Remove all non-alphanumerics except separator
        assert slugify("foo@# bar$%^baz") == "foo-bar-baz"

    def test_strip_nonword_with_ignore(self):
        # Ignore "$", so it is preserved
        assert slugify("foo$ bar", ignore="$") == "foo$-bar"

    def test_strip_nonword_with_separator_in_ignore(self):
        # Ignore "-", use "-" as separator
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_strip_nonword_with_separator_and_ignore_overlap(self):
        # Ignore "_", use "_" as separator
        assert slugify("foo_bar baz", separator="_", ignore="_") == "foo_bar_baz"