# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a temporary slugify_data.json file in the same directory as the implementation.
    """
    # Example transliteration map for tests
    translit_map = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
        "8212": "-",      # — (em dash)
    }
    # Find the directory of the implementation.py file
    import implementation
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    os.remove(data_path)


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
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

    def test_truncate_one_word_fits(self):
        assert slugify("call me maybe", truncate=4) == "call"

    def test_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=0)

    def test_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-5)

    def test_truncate_nonint(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate="ten")

    def test_truncate_bool(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=True)

    def test_non_str_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_special_char(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="✓") == "foo✓bar"


class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration_basic(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "Hello 你好" => "hello-ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_characters(self):
        # ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_string(self):
        # ignore "你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_substring(self):
        # ignore ["你好"] => both "你" and "好" are ignored
        assert slugify("你好，世界", ignore=["你好"]) == "你好-shi-jie"

    def test_unicode_with_non_transliterated_char(self):
        # "abc ☃" (no mapping for snowman) => "abc"
        assert slugify("abc ☃") == "abc"

    def test_unicode_with_accented(self):
        # "Café" (é -> e)
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accented(self):
        # "für élève" (ü->u, é->e, è->e)
        assert slugify("für élève") == "fur-eleve"

    def test_unicode_with_em_dash(self):
        # "foo—bar" (em dash mapped to "-")
        assert slugify("foo—bar") == "foo-bar"

    def test_unicode_with_ignored_em_dash(self):
        # ignore em dash, should be preserved
        assert slugify("foo—bar", ignore="—") == "foo—bar"

    def test_unicode_with_ignored_accented(self):
        # ignore "é"
        assert slugify("Café", ignore="é") == "café"

    def test_unicode_with_ignored_list(self):
        # ignore ["é", "ü"]
        assert slugify("für élève", ignore=["é", "ü"]) == "für-éleve"

    def test_unicode_with_ignored_non_str(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=[1, 2])

    def test_unicode_with_ignored_non_str_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)


class TestSlugifyAllowedCharacters:
    def test_only_alphanum_and_separator(self):
        result = slugify("foo!@#bar$%^baz", separator=".")
        assert result == "foo.bar.baz"

    def test_ignored_characters_preserved(self):
        # ignore "$"
        assert slugify("foo$bar", ignore="$") == "foo$bar"

    def test_ignored_multiple_characters(self):
        # ignore "$#"
        assert slugify("foo$#bar", ignore="$#") == "foo$#bar"

    def test_ignored_separator(self):
        # ignore "-" (should allow hyphens in output)
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignored_separator_and_punctuation(self):
        # ignore "-!"
        assert slugify("foo-bar!baz", ignore="-!") == "foo-bar!baz"

    def test_ignored_unicode(self):
        # ignore "ü"
        assert slugify("für", ignore="ü") == "für"

    def test_ignored_unicode_and_ascii(self):
        # ignore ["ü", "f"]
        assert slugify("für", ignore=["ü", "f"]) == "für"

    def test_ignored_empty_string(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

    def test_ignored_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"


class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All characters are ignored, so they are preserved
        assert slugify("abc", ignore="abc") == "abc"

    def test_all_ignored_and_punctuation(self):
        # All characters and punctuation are ignored, so preserved
        assert slugify("a,b.c", ignore="abc,.") == "a,b.c"

    def test_truncate_with_ignored(self):
        # "foo$bar baz", ignore="$", truncate=7
        # "foo$bar" fits (7 chars), "baz" would exceed
        assert slugify("foo$bar baz", ignore="$", truncate=7) == "foo$bar"

    def test_truncate_with_separator_length(self):
        # "foo bar baz", separator="--", truncate=9
        # "foo--bar" (7 chars + 2 for separator = 9)
        assert slugify("foo bar baz", separator="--", truncate=9) == "foo--bar"

    def test_truncate_with_separator_and_ignored(self):
        # "foo$ bar$ baz$", ignore="$", separator=".", truncate=10
        # "foo$" (4), "bar$" (4+1=5), total 9, next "baz$" would exceed
        assert slugify("foo$ bar$ baz$", ignore="$", separator=".", truncate=10) == "foo$.bar$"

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1 (no word fits)
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3 (fits "foo")
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_ignored_and_separator(self):
        # "a$ b$ c$", ignore="$", separator="-", truncate=5
        # "a$-b$" (2+1+2=5)
        assert slugify("a$ b$ c$", ignore="$", separator="-", truncate=5) == "a$-b$"

    def test_truncate_with_unicode(self):
        # "你好 世界", transliterates to "ni-hao-shi-jie", truncate=5
        # "ni-hao" (2+1+3=6 > 5), so only "ni" fits
        assert slugify("你好 世界", truncate=2) == "ni"

    def test_truncate_with_unicode_and_ignored(self):
        # "你好 世界", ignore="你", transliterates to "你-hao-shi-jie", truncate=4
        # "你" (1), "hao" (1+3=4), so "你-hao"
        assert slugify("你好 世界", ignore="你", truncate=4) == "你-hao"

    def test_truncate_with_unicode_and_ignored_no_fit(self):
        # "你好 世界", ignore="你", truncate=1, only "你" fits
        assert slugify("你好 世界", ignore="你", truncate=1) == "你"

    def test_truncate_with_unicode_and_ignored_none_fit(self):
        # "你好 世界", ignore="你", truncate=0, none fit
        with pytest.raises(ValueError):
            slugify("你好 世界", ignore="你", truncate=0)

    def test_ignore_tuple(self):
        # ignore as tuple
        assert slugify("foo$bar", ignore=("$",)) == "foo$bar"

    def test_ignore_list_of_strings(self):
        # ignore as list of strings
        assert slugify("foo$bar", ignore=["$"]) == "foo$bar"

    def test_ignore_list_of_multi_char_strings(self):
        # ignore as list of multi-char strings
        assert slugify("foo$#bar", ignore=["$#", "b"]) == "foo$#ar"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=object())

    def test_ignore_list_with_non_str(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=["a", 1])

    def test_ignore_none(self):
        assert slugify("foo bar", ignore=None) == "foo-bar"

    def test_ignore_empty(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

    def test_separator_and_ignore_overlap(self):
        # separator is "-", ignore is "-"
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_and_ignore_overlap_multi(self):
        # separator is "--", ignore is "-"
        assert slugify("foo-bar-baz", separator="--", ignore="-") == "foo-bar-baz"

    def test_separator_and_ignore_overlap_unicode(self):
        # separator is "—", ignore is "—"
        assert slugify("foo—bar—baz", separator="—", ignore="—") == "foo—bar—baz"

    def test_separator_and_ignore_overlap_unicode_and_ascii(self):
        # separator is "—", ignore is "-—"
        assert slugify("foo-bar—baz", separator="—", ignore="-—") == "foo-bar—baz"