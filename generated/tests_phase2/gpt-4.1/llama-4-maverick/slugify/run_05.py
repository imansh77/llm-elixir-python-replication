# test_slugify.py

import pytest
import json
import os

from implementation import slugify

import builtins

import unicodedata

import tempfile

@pytest.fixture(autouse=True, scope="module")
def slugify_data_json(tmp_path_factory):
    """
    Creates a slugify_data.json file in the working directory for the duration of the tests.
    """
    # Example transliteration data for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "225": "a",         # á
        "8217": "'",        # ’
    }
    # Write to slugify_data.json in the current working directory
    file_path = os.path.join(os.getcwd(), "slugify_data.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    yield
    os.remove(file_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_with_truncate(self):
        # "call-me-maybe" would be 13, so with truncate=10, only "call-me" fits
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_with_truncate_exact_word(self):
        # "call-me" is 7, "call-me-maybe" is 13, so with truncate=7, only "call-me"
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_with_truncate_too_small(self):
        # "call" is 4, but with truncate=2, no word fits
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_with_truncate_one_word(self):
        # "call" is 4, with truncate=4, only "call" fits
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_with_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_ascii_separator_is_space(self):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_ascii_separator_is_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_is_punctuation(self):
        # Separator is kept, but all other punctuation is removed
        assert slugify("foo! bar? baz.", separator="*") == "foo*bar*baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration_basic(self):
        # "你好" => "ni-hao" (using transliteration data)
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignored(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_partial_ignore(self):
        # "你好，世界", ignore="你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_transliteration_with_nonlatin(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_transliteration_with_umlaut(self):
        # "für" => "fur"
        assert slugify("für") == "fur"

    def test_unicode_transliteration_with_tilde(self):
        # "niño" => "nino"
        assert slugify("niño") == "nino"

    def test_unicode_transliteration_with_acute(self):
        # "árbol" => "arbol"
        assert slugify("árbol") == "arbol"

    def test_unicode_transliteration_with_apostrophe(self):
        # "l’année" => "lannee"
        assert slugify("l’année") == "lannee"

    def test_unicode_transliteration_with_mixed(self):
        # "你好 Café" => "ni-hao-cafe"
        assert slugify("你好 Café") == "ni-hao-cafe"

    def test_unicode_transliteration_with_separator_and_lowercase_false(self):
        # "你好 世界", separator="_", lowercase=False => "Ni_Hao_Shi_Jie"
        assert slugify("你好 世界", separator="_", lowercase=False) == "Ni_Hao_Shi_Jie"

    def test_unicode_transliteration_with_truncate(self):
        # "你好 世界", truncate=5 => "ni"
        assert slugify("你好 世界", truncate=5) == "ni"

    def test_unicode_transliteration_with_truncate_and_separator(self):
        # "你好 世界", separator="_", truncate=6 => "ni_hao"
        assert slugify("你好 世界", separator="_", truncate=6) == "ni_hao"

    def test_unicode_transliteration_with_truncate_too_small(self):
        # "你好 世界", truncate=1 => None
        assert slugify("你好 世界", truncate=1) is None

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # "foo!bar", ignore="!" => "foo!bar"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_list_of_chars(self):
        # "foo!bar?baz", ignore=["!", "?"] => "foo!bar?baz"
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_unicode_char(self):
        # "你好，世界", ignore="，" (Chinese comma U+FF0C) => "ni-hao，shi-jie"
        assert slugify("你好，世界", ignore="，") == "ni-hao，shi-jie"

    def test_ignore_separator_char(self):
        # "foo-bar", ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_separator_and_punctuation(self):
        # "foo-bar!baz", ignore=["-", "!"] => "foo-bar!baz"
        assert slugify("foo-bar!baz", ignore=["-", "!"]) == "foo-bar!baz"

    def test_ignore_with_truncate(self):
        # "foo! bar! baz!", ignore="!", truncate=8 => "foo!bar!"
        assert slugify("foo! bar! baz!", ignore="!", truncate=8) == "foo!bar!"

    def test_ignore_with_separator_and_truncate(self):
        # "foo! bar! baz!", ignore="!", separator="_", truncate=9 => "foo!_bar!"
        assert slugify("foo! bar! baz!", ignore="!", separator="_", truncate=9) == "foo!_bar!"

class TestSlugifyInputValidation:
    def test_non_string_input_int(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_non_string_input_bytes(self):
        with pytest.raises(TypeError):
            slugify(b"hello")

    def test_non_string_input_list(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # All input is ignored, so slug is the ignored chars
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_and_spaces(self):
        # Spaces are replaced by separator, ignored chars are preserved
        assert slugify("! ! !", ignore="!") == "!-!-!"

    def test_ignored_and_truncate(self):
        # "!!!", ignore="!", truncate=2 => "!!"
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_ignored_and_truncate_none_fit(self):
        # "!!!", ignore="!", truncate=0 => None
        assert slugify("!!!", ignore="!", truncate=0) is None

    def test_separator_is_ignored_char(self):
        # Separator is "!", ignore="!" => "foo!bar!baz"
        assert slugify("foo bar baz", separator="!", ignore="!") == "foo!bar!baz"

    def test_separator_and_ignore_overlap(self):
        # Separator is "-", ignore="-" => "foo-bar-baz"
        assert slugify("foo bar baz", separator="-", ignore="-") == "foo-bar-baz"

    def test_separator_is_alphanumeric(self):
        # Separator is "a", should not be removed
        assert slugify("foo bar baz", separator="a") == "foaobaabaz"

    def test_separator_is_unicode(self):
        # Separator is "你", should be preserved
        assert slugify("foo bar baz", separator="你") == "foo你bar你baz"

    def test_ignore_is_empty_list(self):
        # Should behave as if ignore is not set
        assert slugify("foo! bar?", ignore=[]) == "foo-bar"

    def test_ignore_is_empty_string(self):
        # Should behave as if ignore is not set
        assert slugify("foo! bar?", ignore="") == "foo-bar"

    def test_ignore_is_none(self):
        # Should behave as if ignore is not set
        assert slugify("foo! bar?", ignore=None) == "foo-bar"

class TestSlugifySeoAndNormalization:
    def test_leading_and_trailing_whitespace(self):
        assert slugify("   hello world   ") == "hello-world"

    def test_repeated_whitespace(self):
        assert slugify("hello     world") == "hello-world"

    def test_mixed_language_slug(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_slug_contains_only_alphanum_and_separator(self):
        result = slugify("Hello, 世界! 123")
        assert all(
            c.isalnum() or c == "-" for c in result
        )

    def test_slug_with_numbers(self):
        assert slugify("foo 123 bar") == "foo-123-bar"

    def test_slug_with_numbers_and_unicode(self):
        # "你好 123" => "ni-hao-123"
        assert slugify("你好 123") == "ni-hao-123"