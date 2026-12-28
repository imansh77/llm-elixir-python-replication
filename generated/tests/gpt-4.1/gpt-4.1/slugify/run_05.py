# test_slugify.py

import pytest
import json
import os
from unittest import mock

import builtins

from implementation import slugify

@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, tmp_path):
    # Minimal transliteration map for test coverage
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
    }
    slugify_data_path = tmp_path / "slugify_data.json"
    with open(slugify_data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)

    # Patch os.path.dirname(__file__) to tmp_path
    monkeypatch.setattr("os.path.dirname", lambda _: str(tmp_path))
    # Patch open to only intercept slugify_data.json
    orig_open = builtins.open

    def open_patch(path, *args, **kwargs):
        if os.path.basename(path) == "slugify_data.json":
            return orig_open(slugify_data_path, *args, **kwargs)
        return orig_open(path, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", open_patch)
    # Force reload of transliteration map in implementation
    import importlib
    import implementation
    importlib.reload(implementation)
    yield
    importlib.reload(implementation)  # Clean up for other tests

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase_preserved(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == "call"

    def test_ascii_truncate_none_fit(self):
        assert slugify("Hello world", truncate=1) is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_separator_multi(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_ascii_separator_strip(self):
        assert slugify("  foo  ", separator="-") == "foo"

    def test_ascii_separator_collapse(self):
        assert slugify("foo   bar", separator="--") == "foo--bar"

    def test_ascii_separator_invalid(self):
        with pytest.raises(ValueError):
            slugify("foo", separator="")

    def test_ascii_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_transliteration_with_ignore(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_str(self):
        # "你好，世界", ignore="你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_transliteration_with_nonlatin(self):
        # "Café" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_transliteration_with_multiple(self):
        # "für élève" (ü -> u, é -> e)
        assert slugify("für élève") == "fur-eleve"

    def test_unicode_transliteration_with_nonlatin_and_ascii(self):
        # "Señor" (ñ -> n)
        assert slugify("Señor") == "senor"

    def test_unicode_transliteration_with_ignore_and_truncate(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 => "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

    def test_unicode_transliteration_with_truncate_breaks_word(self):
        # "你好世界", truncate=2 (should not break word, so None)
        assert slugify("你好世界", truncate=2) is None

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_list(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_nonexistent(self):
        # "foo bar", ignore="x" (no effect)
        assert slugify("foo bar", ignore="x") == "foo-bar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "foo bar", truncate=7 => "foo-bar"
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_just_under(self):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_just_over(self):
        # "foo bar baz", truncate=8 => "foo-bar"
        assert slugify("foo bar baz", truncate=8) == "foo-bar"

    def test_truncate_none_fit(self):
        # "foobar", truncate=2 => None
        assert slugify("foobar", truncate=2) is None

    def test_truncate_invalid_type(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)
        with pytest.raises(ValueError):
            slugify("foo", truncate="abc")

class TestSlugifySeparatorEdgeCases:
    def test_separator_leading_trailing(self):
        # " foo " => "foo"
        assert slugify(" foo ") == "foo"

    def test_separator_repeated(self):
        # "foo   bar" => "foo-bar"
        assert slugify("foo   bar") == "foo-bar"

    def test_separator_multi_char(self):
        # "foo bar", separator="--" => "foo--bar"
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_separator_only(self):
        # "----" => None
        assert slugify("----") is None

    def test_separator_in_ignore(self):
        # "foo-bar", ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

class TestSlugifyOutputSanity:
    def test_output_contains_only_alphanum_and_separator(self):
        s = slugify("foo!@# bar$%^ baz*&")
        assert s == "foo-bar-baz"
        assert all(c.isalnum() or c == "-" for c in s)

    def test_output_no_leading_trailing_separator(self):
        s = slugify("   foo   ")
        assert s == "foo"

    def test_output_no_repeated_separator(self):
        s = slugify("foo    bar")
        assert s == "foo-bar"

    def test_output_none_for_empty(self):
        assert slugify("") is None

    def test_output_none_for_separator_only(self):
        assert slugify("----") is None

    def test_output_none_for_punctuation_only(self):
        assert slugify("!!!") is None

class TestSlugifyIntegration:
    def test_mixed_language_and_options(self):
        # "你好, world! Café", ignore=["你"], separator="_", lowercase=False, truncate=12
        # "你_hao_world"
        assert slugify("你好, world! Café", ignore=["你"], separator="_", lowercase=False, truncate=12) == "你_hao_world"

    def test_long_input_with_truncate(self):
        # "foo bar baz qux quux", truncate=11 => "foo-bar-baz"
        assert slugify("foo bar baz qux quux", truncate=11) == "foo-bar-baz"

    def test_long_input_with_truncate_and_separator(self):
        # "foo bar baz qux", separator="__", truncate=10 => "foo__bar"
        assert slugify("foo bar baz qux", separator="__", truncate=10) == "foo__bar"

    def test_ignore_and_separator(self):
        # "foo-bar", ignore="-", separator="_" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="_") == "foo-bar"