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
    """
    Creates a slugify_data.json file in the same directory as the implementation.
    The file contains mappings for:
        "20320": "Ni "   # 你
        "22909": "Hao "  # 好
        "19990": "Shi "  # 世
        "30028": "Jie "  # 界
        "233": "e"       # é
        "252": "u"       # ü
    """
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
        "233": "e",
        "252": "u"
    }
    # Find the implementation.py location
    import implementation
    impl_path = Path(implementation.__file__).parent
    slugify_json_path = impl_path / "slugify_data.json"
    with open(slugify_json_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    yield
    slugify_json_path.unlink(missing_ok=True)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_leading_trailing_spaces(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_spaces(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_spaces_only(self):
        assert slugify("     ") is None

    def test_ascii_truncate_exact(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        # "call" (4), "me" (2), "maybe" (5), separator (1)
        # truncate=2: no word fits
        assert slugify("call me maybe", truncate=2) is None

    def test_ascii_truncate_partial_word(self):
        # "call" (4), "me" (2), "maybe" (5), separator (1)
        # truncate=5: "call" fits, separator would make 5+1=6, so only "call"
        assert slugify("call me maybe", truncate=5) == "call"

    def test_ascii_truncate_with_separator(self):
        # "foo-bar-baz", truncate=7: "foo" (3), sep (1), "bar" (3) = 7
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_truncate_with_separator_and_no_word_fit(self):
        # "foo-bar", truncate=1: no word fits
        assert slugify("foo bar", truncate=1) is None

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "Ni Hao " => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" => "Ni Hao , Shi Jie " => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_transliteration_with_ignore(self):
        # ignore ["你", "好"], so "你好，世界" => "你好，Shi Jie " => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_and_separator(self):
        # ignore ["你"], separator="_"
        # "你好，世界" => "你Hao , Shi Jie " => "你hao_shi_jie"
        assert slugify("你好，世界", ignore=["你"], separator="_") == "你hao_shi_jie"

    def test_unicode_transliteration_with_accented(self):
        # "Café" => "Cafe" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_transliteration_with_umlaut(self):
        # "für" => "fur" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_transliteration_with_mixed(self):
        # "你好 Café" => "Ni Hao  Cafe" => "ni-hao-cafe"
        assert slugify("你好 Café") == "ni-hao-cafe"

    def test_unicode_transliteration_with_ignore_and_accented(self):
        # ignore "é", so "Café" => "Café" => "café"
        assert slugify("Café", ignore=["é"]) == "café"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # ignore "!", so "Hello!" => "hello!"
        assert slugify("Hello!", ignore=["!"]) == "hello!"

    def test_ignore_multiple_chars(self):
        # ignore ["!", ","], so "Hello, World!" => "hello,-world!"
        assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

    def test_ignore_list_and_separator(self):
        # ignore ["!"], separator="_"
        assert slugify("Wow! Amazing!", ignore=["!"], separator="_") == "wow!_amazing!"

    def test_ignore_string(self):
        # ignore="!", should behave like ignore=["!"]
        assert slugify("Hello!", ignore="!") == "hello!"

    def test_ignore_unicode(self):
        # ignore ["你"], so "你好" => "你hao"
        assert slugify("你好", ignore=["你"]) == "你hao"

    def test_ignore_separator_char(self):
        # ignore ["-"], so "foo-bar" => "foo-bar"
        assert slugify("foo-bar", ignore=["-"]) == "foo-bar"

class TestSlugifySeparator:
    def test_separator_multi_char(self):
        # separator="--"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_empty(self):
        # separator="", so "foo bar" => "foobar"
        assert slugify("foo bar", separator="") == "foobar"

    def test_separator_special_char(self):
        # separator="*", so "foo bar" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_unicode(self):
        # separator="✓", so "foo bar" => "foo✓bar"
        assert slugify("foo bar", separator="✓") == "foo✓bar"

class TestSlugifyValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_bytes_input(self):
        with pytest.raises(TypeError):
            slugify(b"foo")

    def test_invalid_utf8(self):
        # All Python str are valid UTF-8, so this is not possible
        pass

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # All chars are ignored, so output is the same as input
        assert slugify("!!!", ignore=["!"]) == "!!!"

    def test_only_ignored_and_spaces(self):
        # "   !!!   ", ignore "!", should return "!!!"
        assert slugify("   !!!   ", ignore=["!"]) == "!!!"

    def test_ignored_and_punctuation(self):
        # "foo! bar?", ignore "!", should return "foo! bar"
        assert slugify("foo! bar?", ignore=["!"]) == "foo!-bar"

    def test_ignored_and_truncate(self):
        # "foo! bar!", ignore "!", truncate=5
        # "foo!" (4), sep (1), "bar!" (4) => "foo!" fits, sep+bar! would be 9
        assert slugify("foo! bar!", ignore=["!"], truncate=5) == "foo!"

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1, no word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3, "foo" fits
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator_long(self):
        # "foo bar baz", separator="--", truncate=9
        # "foo" (3), sep (2), "bar" (3), sep (2), "baz" (3)
        # "foo--bar" = 3+2+3=8, next sep+baz would be 2+3=5, total 13>9
        assert slugify("foo bar baz", separator="--", truncate=9) == "foo--bar"

    def test_truncate_with_separator_and_ignore(self):
        # "foo! bar!", ignore "!", separator="_", truncate=8
        # "foo!" (4), sep (1), "bar!" (4) = 9, only "foo!" fits
        assert slugify("foo! bar!", ignore=["!"], separator="_", truncate=5) == "foo!"

class TestSlugifyNoTranslitFile:
    def test_slugify_works_without_translit_file(self, monkeypatch):
        # Remove the translit file and test fallback
        import implementation
        slugify_json_path = Path(implementation.__file__).parent / "slugify_data.json"
        if slugify_json_path.exists():
            slugify_json_path.unlink()
        # Should still slugify ASCII
        assert slugify("Hello, World!") == "hello-world"
        # Should not transliterate unicode, so "你好" remains as is, but will be removed as non-alnum
        assert slugify("你好") is None