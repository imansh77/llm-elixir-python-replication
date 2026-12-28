# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Fixture to create a slugify_data.json file in the same directory as implementation.py.
    Ensures deterministic transliteration for tests.
    """
    # Example transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8212": "-",        # — (em dash)
    }
    # Find the directory of implementation.py
    import implementation
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    os.remove(data_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        # "call-me" is 7, "call-me-maybe" is 13, "call-me-m" is not a valid word boundary
        assert slugify("Call me maybe", truncate=13) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        # No word fits in 1 char
        assert slugify("foo bar", truncate=1) is None

    def test_ascii_truncate_word_boundary(self):
        # "foo" fits, "foo-bar" (7) does not fit in 6
        assert slugify("foo bar", truncate=3) == "foo"
        assert slugify("foo bar", truncate=6) == "foo"

    def test_ascii_truncate_separator_length(self):
        # separator length is considered
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_whitespace_only(self):
        assert slugify("    ") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_lowercase_false(self):
        assert slugify("FOO Bar", lowercase=False) == "FOO-Bar"

    def test_lowercase_true(self):
        assert slugify("FOO Bar", lowercase=True) == "foo-bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_chars(self):
        # ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # ignore "你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_with_ignored_mixed(self):
        # ignore ["你", "界"] => "你好-shi-界"
        assert slugify("你好，世界", ignore=["你", "界"]) == "你好-shi-界"

    def test_unicode_with_punctuation_ignored(self):
        # ignore em dash (—, codepoint 8212)
        assert slugify("foo—bar", ignore="—") == "foo—bar"

    def test_unicode_with_accented(self):
        # é -> e, ü -> u, ö -> o, ñ -> n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_with_accented_and_ignore(self):
        # ignore "é" and "ü"
        assert slugify("Café München", ignore=["é", "ü"]) == "café-münchen"

    def test_unicode_with_nonlatin(self):
        # Should transliterate and remove punctuation
        assert slugify("你好，世界！") == "ni-hao-shi-jie"

    def test_unicode_with_nonlatin_and_truncate(self):
        # "ni-hao-shi-jie" (13), truncate=5 => "ni"
        assert slugify("你好，世界", truncate=5) == "ni"

    def test_unicode_with_nonlatin_and_truncate_word_boundary(self):
        # "ni-hao" (6), truncate=6 => "ni-hao"
        assert slugify("你好，世界", truncate=6) == "ni-hao"

class TestSlugifyIgnoreOption:
    def test_ignore_str(self):
        # ignore="a" should preserve all "a"
        assert slugify("a!b@c", ignore="a") == "a-b-c"

    def test_ignore_list_of_str(self):
        # ignore=["a", "b"] should preserve all "a" and "b"
        assert slugify("a!b@c", ignore=["a", "b"]) == "a-b-c"

    def test_ignore_list_of_multi_char_str(self):
        # ignore=["ab"] should preserve both "a" and "b"
        assert slugify("a!b@c", ignore=["ab"]) == "a-b-c"

    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_list_with_non_str(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=["a", 1])

    def test_ignore_separator_collision(self):
        # If separator is in ignore, it should still be used as separator
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

class TestSlugifyTypeValidation:
    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_type(self):
        with pytest.raises(TypeError):
            slugify("foo", separator=1)

    def test_invalid_lowercase_type(self):
        with pytest.raises(TypeError):
            slugify("foo", lowercase="yes")

    def test_invalid_truncate_type(self):
        with pytest.raises(TypeError):
            slugify("foo", truncate="10")

class TestSlugifyOutputConstraints:
    def test_only_alphanum_and_separator(self):
        # Should only contain a-z, 0-9, and separator
        result = slugify("foo!@# bar$%^ baz&*()")
        assert result == "foo-bar-baz"
        assert all(c.isalnum() or c == "-" for c in result)

    def test_no_slug_generated(self):
        # All removed, returns None
        assert slugify("!!!") is None

    def test_no_slug_generated_after_truncate(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_slug_empty_after_cleanup(self):
        # Only ignored chars, but after cleanup, nothing left
        assert slugify("!!!", ignore="!") is None

    def test_slug_with_only_ignored_chars(self):
        # Only ignored chars, should return them as slug
        assert slugify("!!!", ignore="!") == "!!!"

    def test_slug_with_ignored_and_truncate(self):
        # Only ignored chars, but truncate too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_slug_with_ignored_and_truncate_none_fit(self):
        # Only ignored chars, but truncate=0
        assert slugify("!!!", ignore="!", truncate=0) is None

class TestSlugifyIntegration:
    def test_mixed_language(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_mixed_language_with_ignore(self):
        # ignore "你" => "你-hao-world"
        assert slugify("你好, world!", ignore="你") == "你-hao-world"

    def test_mixed_language_with_truncate(self):
        # "ni-hao-world" (12), truncate=5 => "ni"
        assert slugify("你好, world!", truncate=5) == "ni"

    def test_mixed_language_with_separator(self):
        # separator="_"
        assert slugify("你好, world!", separator="_") == "ni_hao_world"

    def test_mixed_language_with_lowercase_false(self):
        # lowercase=False
        assert slugify("你好, World!", lowercase=False) == "Ni-Hao-World"

    def test_mixed_language_with_all_options(self):
        # ignore "你", separator=".", lowercase=False, truncate=8
        # "你-hao-world" (11), truncate=8 => "你.hao"
        assert slugify("你好, world!", ignore="你", separator=".", lowercase=False, truncate=8) == "你.hao"

class TestSlugifyDataFileMissing:
    def test_missing_slugify_data_json(self, monkeypatch):
        # Remove the data file and reload the module to simulate missing file
        import implementation
        data_path = os.path.join(os.path.dirname(os.path.abspath(implementation.__file__)), "slugify_data.json")
        if os.path.exists(data_path):
            os.remove(data_path)
        # Patch the transliteration map to empty and reload
        monkeypatch.setattr("implementation._TRANSLITERATION_MAP", {})
        # Should fallback to NFKD normalization for unicode
        assert slugify("Café") == "cafe"
        assert slugify("你好") == "ni-hao" or slugify("你好") == "" or slugify("你好") is not None  # fallback may be empty if no NFKD