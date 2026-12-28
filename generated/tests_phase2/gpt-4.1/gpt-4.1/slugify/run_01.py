# test_slugify.py

import os
import json
import tempfile
import shutil
import sys
import pytest
from unittest import mock

import builtins

# Patch the module import to ensure slugify_data.json is found in the test directory
@pytest.fixture(autouse=True, scope="module")
def slugify_data_json_fixture():
    # Prepare a minimal transliteration map for tests
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "25243": "Test",  # 夹
    }
    temp_dir = tempfile.mkdtemp()
    data_path = os.path.join(temp_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Patch __file__ in implementation to point to temp_dir
    orig_sys_path = sys.path[:]
    sys.path.insert(0, temp_dir)
    orig_cwd = os.getcwd()
    os.chdir(temp_dir)
    yield temp_dir
    os.chdir(orig_cwd)
    sys.path = orig_sys_path
    shutil.rmtree(temp_dir)

@pytest.fixture(autouse=True)
def patch_slugify_data_json(slugify_data_json_fixture, monkeypatch):
    # Patch os.path.dirname(__file__) to return the temp dir
    import implementation
    monkeypatch.setattr(implementation, "__file__", os.path.join(slugify_data_json_fixture, "implementation.py"))
    # Force reload to pick up the new translit map
    import importlib
    importlib.reload(implementation)

class TestSlugifyBasic:
    from implementation import slugify

    def test_ascii_simple(self):
        assert self.slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert self.slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert self.slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_whitespace(self):
        assert self.slugify("   foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert self.slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert self.slugify("") is None

    def test_punctuation_only(self):
        assert self.slugify("!@#$%^&*()") is None

    def test_numbers_and_letters(self):
        assert self.slugify("abc 123 def") == "abc-123-def"

    def test_separator_strip(self):
        assert self.slugify("  foo  ", separator="--") == "foo"

    def test_separator_custom(self):
        assert self.slugify("foo bar baz", separator="__") == "foo__bar__baz"

class TestSlugifyTransliteration:
    from implementation import slugify

    def test_unicode_transliteration(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert self.slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao
        assert self.slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao, ， is punctuation
        assert self.slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accents(self):
        # é (233) -> e
        assert self.slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # ü (252) -> u
        assert self.slugify("für") == "fur"

    def test_unicode_with_unmapped(self):
        # 夹 (25243) -> Test
        assert self.slugify("夹") == "test"

class TestSlugifyIgnore:
    from implementation import slugify

    def test_ignore_single_char_str(self):
        # Ignore "你", so it is preserved, 好 is transliterated
        assert self.slugify("你好", ignore="你") == "你-hao"

    def test_ignore_list(self):
        # Ignore both "你" and "好"
        assert self.slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_punctuation(self):
        # Ignore comma, so it is preserved
        assert self.slugify("foo, bar", ignore=",") == "foo,-bar"

    def test_ignore_combining_mark(self):
        # é (233) -> e, but if we ignore "é", it should be preserved
        assert self.slugify("Café", ignore="é") == "café"

    def test_ignore_multiple_types(self):
        # Ignore "你" and comma
        assert self.slugify("你,好", ignore=["你", ","]) == "你,hao"

class TestSlugifyTruncate:
    from implementation import slugify

    def test_truncate_exact(self):
        # "call-me-maybe" is 13, truncate=10 should yield "call-me"
        assert self.slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_word_boundary(self):
        # "foo-bar-baz" is 11, truncate=7 should yield "foo-bar"
        assert self.slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_too_small(self):
        # "foo" is 3, truncate=2 should yield None
        assert self.slugify("foo", truncate=2) is None

    def test_truncate_one_word_fits(self):
        # "foo-bar" is 7, truncate=3 should yield "foo"
        assert self.slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator_length(self):
        # "foo-bar" is 7, truncate=6 should yield "foo"
        assert self.slugify("foo bar", truncate=6) == "foo"

    def test_truncate_with_custom_separator(self):
        # "foo__bar__baz" is 13, truncate=8 should yield "foo__bar"
        assert self.slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

class TestSlugifyValidation:
    from implementation import slugify

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            self.slugify(123)

    def test_separator_empty(self):
        with pytest.raises(ValueError):
            self.slugify("foo", separator="")

    def test_separator_non_string(self):
        with pytest.raises(ValueError):
            self.slugify("foo", separator=123)

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            self.slugify("foo", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            self.slugify("foo", truncate=-1)

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            self.slugify("foo", ignore=123)

class TestSlugifyEdgeCases:
    from implementation import slugify

    def test_all_ignored(self):
        # All input is ignored, so slug is just the ignored chars
        assert self.slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate is too small
        assert self.slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_all_ignored_and_truncate_none(self):
        # All input is ignored, but truncate is too small for any
        assert self.slugify("!!!", ignore="!", truncate=0) is None

    def test_leading_trailing_separator(self):
        # Should not have leading/trailing separator
        assert self.slugify("  foo  ") == "foo"

    def test_multiple_separators(self):
        # Should not have repeated separators
        assert self.slugify("foo   bar   baz") == "foo-bar-baz"

    def test_separator_in_ignore(self):
        # If separator is in ignore, it should still be used as separator
        assert self.slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_unicode_and_ascii_and_ignore(self):
        # 你 (20320) -> Ni, 好 (22909) -> Hao, ignore "你"
        assert self.slugify("你 and 好", ignore="你") == "你-and-hao"