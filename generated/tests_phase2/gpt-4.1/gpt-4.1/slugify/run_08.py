# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def translit_map_mock(tmp_path, monkeypatch):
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
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch the module's __file__ to point to tmp_path
    import implementation
    monkeypatch.setattr(implementation, "__file__", str(tmp_path / "implementation.py"))
    # Patch the transliteration map to reload from our test file
    monkeypatch.setattr(implementation, "_TRANSLIT_MAP", translit_data)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_strip_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_punctuation(self):
        assert slugify("foo---bar...baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_strip(self):
        assert slugify("--foo--bar--") == "foo-bar"

    def test_ascii_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multi(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_ascii_separator_invalid(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_ascii_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "Ni-Hao"
        assert slugify("你好", lowercase=False) == "Ni-Hao"

    def test_unicode_transliteration_lowercase(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii_unicode(self):
        # "Hello 你好" => "hello-ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # "你好，世界", ignore="你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_list(self):
        # "你好，世界", ignore=["你"] => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_with_ignored_nonexistent(self):
        # "你好，世界", ignore=["x"] => "ni-hao-shi-jie"
        assert slugify("你好，世界", ignore=["x"]) == "ni-hao-shi-jie"

    def test_unicode_with_combining_marks(self):
        # "Café" (with é as U+00E9) => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" (ü as U+00FC) => "fur"
        assert slugify("für") == "fur"

    def test_unicode_with_umlaut_o(self):
        # "schön" (ö as U+00F6) => "schon"
        assert slugify("schön") == "schon"

    def test_unicode_with_multiple_transliterations(self):
        # "你好世界" => "ni-hao-shi-jie"
        assert slugify("你好世界") == "ni-hao-shi-jie"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call me maybe" => "call-me-maybe" (len=13), truncate=13
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        # "call me maybe" => "call-me", truncate=10
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_one_word(self):
        # "call me maybe" => "call", truncate=4
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_too_small(self):
        # "call me maybe" => None, truncate=1 (no word fits)
        assert slugify("call me maybe", truncate=1) is None

    def test_truncate_separator_multi(self):
        # "foo bar baz", separator="--", truncate=7 => "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=7) == "foo--bar"

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="abc")

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # "foo,bar" with ignore="," => "foo,bar"
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_multiple(self):
        # "foo,bar.baz" with ignore=[",", "."] => "foo,bar.baz"
        assert slugify("foo,bar.baz", ignore=[",", "."]) == "foo,bar.baz"

    def test_ignore_and_separator(self):
        # "foo, bar" with ignore=",", separator="_" => "foo,bar"
        assert slugify("foo, bar", ignore=",", separator="_") == "foo,bar"

    def test_ignore_unicode(self):
        # "你好，世界", ignore="，" (Chinese comma U+FF0C) => "ni-hao，shi-jie"
        assert slugify("你好，世界", ignore="，") == "ni-hao，shi-jie"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyEdgeCases:
    def test_only_ignored(self):
        # Only ignored chars, e.g. ignore="!" and input="!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_spaces(self):
        # Only ignored chars and spaces, e.g. ignore="!" and input=" ! ! "
        assert slugify(" ! ! ", ignore="!") == "!!!"

    def test_only_ignored_and_punct(self):
        # Only ignored chars and other punct, e.g. ignore="!" and input="!?!"
        assert slugify("!?!", ignore="!") == "!!"

    def test_ignored_and_truncate(self):
        # "foo! bar!" with ignore="!", truncate=7 => "foo!bar"
        assert slugify("foo! bar!", ignore="!", truncate=7) == "foo!bar"

    def test_ignored_and_truncate_too_small(self):
        # "foo! bar!" with ignore="!", truncate=2 => None (no word fits)
        assert slugify("foo! bar!", ignore="!", truncate=2) is None

    def test_ignored_and_separator_multi(self):
        # "foo! bar!" with ignore="!", separator="__", => "foo!__bar!"
        assert slugify("foo! bar!", ignore="!", separator="__") == "foo!__bar!"

    def test_ignored_and_lowercase_false(self):
        # "FOO! BAR!" with ignore="!", lowercase=False => "FOO!BAR!"
        assert slugify("FOO! BAR!", ignore="!", lowercase=False) == "FOO!BAR!"

class TestSlugifySeoExamples:
    def test_seo_slug(self):
        # "Best cafés in München!" => "best-cafes-in-munchen"
        assert slugify("Best cafés in München!") == "best-cafes-in-munchen"

    def test_seo_slug_with_unicode(self):
        # "你好，世界! Best cafés." => "ni-hao-shi-jie-best-cafes"
        assert slugify("你好，世界! Best cafés.") == "ni-hao-shi-jie-best-cafes"

    def test_seo_slug_with_ignored_and_truncate(self):
        # "你好，世界! Best cafés.", ignore=["你", "好"], truncate=15 => "你好-shi-jie-best"
        assert slugify("你好，世界! Best cafés.", ignore=["你", "好"], truncate=15) == "你好-shi-jie-best"