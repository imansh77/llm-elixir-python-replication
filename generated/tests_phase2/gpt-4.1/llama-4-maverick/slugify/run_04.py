# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    """
    Creates a slugify_data.json file in the working directory for the duration of the tests.
    """
    # Example transliteration data for test coverage
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "8217": "'",      # ’
        "8216": "'",      # ‘
        "8211": "-",      # –
        "8212": "-",      # —
        "231": "c",       # ç
    }
    cwd = os.getcwd()
    file_path = os.path.join(cwd, "slugify_data.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    yield
    os.remove(file_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_truncate_one_word(self):
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_ascii_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_punctuation_only(self):
        assert slugify("!!!") is None

    def test_ascii_whitespace_only(self):
        assert slugify("    ") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii(self):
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

    def test_unicode_with_cedilla(self):
        # "façade" => "facade"
        assert slugify("façade") == "facade"

    def test_unicode_dash_variants(self):
        # "foo–bar—baz" (en dash, em dash) => "foo-bar-baz"
        assert slugify("foo–bar—baz") == "foo-bar-baz"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # "你好，世界", ignore="你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_multiple_chars_list(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_multiple_chars_str(self):
        # "你好，世界", ignore="你好" => "你好-shi-jie"
        assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self):
        # "foo,bar!", ignore="," => "foo,bar"
        assert slugify("foo,bar!", ignore=",") == "foo,bar"

    def test_ignore_unicode_punctuation(self):
        # "foo—bar", ignore="—" => "foo—bar"
        assert slugify("foo—bar", ignore="—") == "foo—bar"

    def test_ignore_separator_char(self):
        # "foo-bar", ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_truncate(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 => "你好-shi"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好-shi"

class TestSlugifyEdgeCases:
    def test_only_ignored_chars(self):
        # "!!!", ignore="!" => "!!!"
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_ignored_chars_truncate(self):
        # "!!!", ignore="!", truncate=2 => "!!"
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_separator_is_empty(self):
        # "foo bar baz", separator="" => "foobarbaz"
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_space(self):
        # "foo bar", separator=" " => "foo bar"
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_punctuation(self):
        # "foo bar", separator="." => "foo.bar"
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1 => None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3 => "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_with_separator(self):
        # "foo bar", truncate=4 => "foo"
        assert slugify("foo bar", truncate=4) == "foo"

    def test_truncate_with_separator_and_two_words(self):
        # "foo bar", truncate=7 => "foo-bar"
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_truncate_with_separator_and_three_words(self):
        # "foo bar baz", truncate=11 => "foo-bar-baz"
        assert slugify("foo bar baz", truncate=11) == "foo-bar-baz"

    def test_truncate_with_separator_and_three_words_cut(self):
        # "foo bar baz", truncate=10 => "foo-bar"
        assert slugify("foo bar baz", truncate=10) == "foo-bar"

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # "你好" is valid UTF-8
        assert slugify("你好") == "ni-hao"

    def test_non_utf8_input(self):
        # Python 3 str is always Unicode, so this is not applicable.
        # This test is a placeholder for completeness.
        assert slugify("abc") == "abc"

    def test_none_input(self):
        # Not specified; should raise TypeError
        with pytest.raises(TypeError):
            slugify(None)

    def test_integer_input(self):
        # Not specified; should raise TypeError
        with pytest.raises(TypeError):
            slugify(123)

class TestSlugifySeparatorBehavior:
    def test_separator_removed_from_output(self):
        # Only separator and alphanumerics allowed
        assert slugify("foo@bar#baz", separator="_") == "foo_bar_baz"

    def test_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_unicode(self):
        assert slugify("foo bar", separator="—") == "foo—bar"

    def test_separator_and_ignore_overlap(self):
        # If separator is also in ignore, it should be preserved
        assert slugify("foo-bar", separator="-", ignore="-") == "foo-bar"

class TestSlugifyCasing:
    def test_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"

    def test_lowercase_false(self):
        assert slugify("FOO BAR", lowercase=False) == "FOO-BAR"

    def test_lowercase_mixed(self):
        assert slugify("Foo Bar", lowercase=True) == "foo-bar"
        assert slugify("Foo Bar", lowercase=False) == "Foo-Bar"