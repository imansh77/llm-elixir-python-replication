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
    The file is populated with a minimal transliteration mapping for test coverage.
    """
    # Minimal transliteration data for test coverage
    translit_data = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "'",        # ’ (right single quotation mark)
    }
    # Find the directory of the implementation.py file
    import implementation
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    yield
    os.remove(data_path)


class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_with_ignore_str(self):
        assert slugify("foo!bar?baz", ignore="!?") == "foo!bar?baz"

    def test_ascii_with_ignore_list(self):
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ascii_with_ignore_and_separator(self):
        assert slugify("foo! bar? baz", ignore="!?", separator="_") == "foo!_bar?_baz"

    def test_ascii_with_ignore_and_truncate(self):
        assert slugify("foo! bar? baz", ignore="!?", truncate=7) == "foo!"

    def test_ascii_with_ignore_and_lowercase_false(self):
        assert slugify("FOO! BAR? BAZ", ignore="!?", lowercase=False) == "FOO!BAR?BAZ"

    def test_ascii_with_ignore_and_lowercase_true(self):
        assert slugify("FOO! BAR? BAZ", ignore="!?", lowercase=True) == "foo!bar?baz"

    def test_ascii_with_ignore_and_custom_separator(self):
        assert slugify("foo! bar? baz", ignore="!?", separator="") == "foo!bar?baz"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # 你好，世界 => ni-hao-shi-jie (using translit_data)
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_transliteration_with_ignore(self):
        # ignore ["你", "好"] => 你好-shi-jie
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration_with_ignore_str(self):
        # ignore "你" => 你-hao-shi-jie
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_unicode_mixed_ascii(self):
        assert slugify("Hello 你好 World!") == "hello-ni-hao-world"

    def test_unicode_with_accents(self):
        # é => e, ü => u, ö => o, ñ => n
        assert slugify("Café München señor") == "cafe-munchen-senor"

    def test_unicode_with_custom_separator(self):
        assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_with_truncate(self):
        # "ni-hao-shi-jie" (length 13), truncate=5 => "ni"
        assert slugify("你好，世界", truncate=5) == "ni"

    def test_unicode_with_truncate_middle(self):
        # "ni-hao-shi-jie" (length 13), truncate=7 => "ni-hao"
        assert slugify("你好，世界", truncate=7) == "ni-hao"

    def test_unicode_with_truncate_exact(self):
        # "ni-hao-shi-jie" (length 13), truncate=13 => "ni-hao-shi-jie"
        assert slugify("你好，世界", truncate=13) == "ni-hao-shi-jie"

    def test_unicode_with_truncate_too_small(self):
        # All words longer than 1 char
        assert slugify("你好，世界", truncate=1) is None

    def test_unicode_with_ignore_and_truncate(self):
        # ignore ["你", "好"], result: "你好-shi-jie", truncate=5 => "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

    def test_unicode_with_ignore_and_truncate_middle(self):
        # ignore ["你", "好"], result: "你好-shi-jie", truncate=7 => "你好-shi"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=7) == "你好-shi"

    def test_unicode_with_ignore_and_truncate_too_small(self):
        # ignore ["你", "好"], result: "你好-shi-jie", truncate=1 => None
        assert slugify("你好，世界", ignore=["你", "好"], truncate=1) is None

    def test_unicode_with_ignore_and_separator(self):
        # ignore ["你"], separator="_"
        assert slugify("你好，世界", ignore=["你"], separator="_") == "你_hao_shi_jie"

    def test_unicode_with_ignore_and_lowercase_false(self):
        # ignore ["你"], lowercase=False
        assert slugify("你好，世界", ignore=["你"], lowercase=False) == "你-Hao-Shi-Jie"

    def test_unicode_with_ignore_and_lowercase_true(self):
        # ignore ["你"], lowercase=True
        assert slugify("你好，世界", ignore=["你"], lowercase=True) == "你-hao-shi-jie"

    def test_unicode_with_non_ascii_punctuation(self):
        # ’ (right single quote) is mapped to "'"
        assert slugify("rock’n’roll") == "rock'n'roll"

    def test_unicode_with_non_ascii_punctuation_and_ignore(self):
        # ’ is mapped to "'", but if ignored, it is preserved as ’
        assert slugify("rock’n’roll", ignore="’") == "rock’n’roll"


class TestSlugifyValidation:
    def test_type_error_string(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_type_error_separator(self):
        with pytest.raises(TypeError):
            slugify("foo", separator=123)

    def test_type_error_lowercase(self):
        with pytest.raises(TypeError):
            slugify("foo", lowercase="yes")

    def test_type_error_truncate(self):
        with pytest.raises(TypeError):
            slugify("foo", truncate="10")

    def test_value_error_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_type_error_ignore(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

    def test_ignore_list_of_strings(self):
        # ignore=["ab", "c"] => ignore "a", "b", "c"
        assert slugify("a!b?c", ignore=["ab", "c"]) == "a!b?c"

    def test_ignore_empty_list(self):
        assert slugify("foo!bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_str(self):
        assert slugify("foo!bar", ignore="") == "foo-bar"

    def test_ignore_none(self):
        assert slugify("foo!bar", ignore=None) == "foo-bar"

    def test_truncate_none(self):
        assert slugify("foo bar baz", truncate=None) == "foo-bar-baz"

    def test_separator_empty_string(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_lowercase_true(self):
        assert slugify("FOO BAR", lowercase=True) == "foo-bar"

    def test_lowercase_false(self):
        assert slugify("FOO BAR", lowercase=False) == "FOO-BAR"

    def test_ignore_preserves_case_when_lowercase_true(self):
        # ignore "F", lowercase=True, "FOO" -> "Foo"
        assert slugify("FOO BAR", ignore="F", lowercase=True) == "Foo-bar"

    def test_ignore_preserves_case_when_lowercase_false(self):
        # ignore "F", lowercase=False, "FOO" -> "FOO"
        assert slugify("FOO BAR", ignore="F", lowercase=False) == "FOO-BAR"

    def test_ignore_preserves_multiple_chars(self):
        # ignore "FB", "FOO BAR" -> "FOO BAR"
        assert slugify("FOO BAR", ignore="FB", lowercase=True) == "FOO-BAR"

    def test_ignore_with_separator_and_truncate(self):
        # ignore "!", separator="_", truncate=7, "foo! bar baz" -> "foo!_bar"
        assert slugify("foo! bar baz", ignore="!", separator="_", truncate=7) == "foo!_bar"

    def test_ignore_with_separator_and_truncate_too_small(self):
        # ignore "!", separator="_", truncate=2, "foo! bar baz" -> None
        assert slugify("foo! bar baz", ignore="!", separator="_", truncate=2) is None