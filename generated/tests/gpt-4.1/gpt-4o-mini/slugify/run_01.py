# test_slugify.py

import pytest
import json
from unittest import mock
from implementation import slugify

@pytest.fixture
def transliteration_data():
    # Example transliteration data for testing
    return {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "25240": "de",      # 的
        "8217": "'",        # ’
    }

@pytest.fixture(autouse=True)
def mock_load_transliteration_data(transliteration_data):
    with mock.patch("implementation.load_transliteration_data", return_value=transliteration_data):
        yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_with_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_with_truncate_exact(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_with_truncate_too_small(self):
        assert slugify("foo bar", truncate=1) is None

    def test_ascii_with_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_ascii_with_multiple_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ascii_with_repeated_punctuation(self):
        assert slugify("foo!!! bar???") == "foo-bar"

    def test_ascii_with_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multiple(self):
        assert slugify("foo   bar", separator="__") == "foo__bar"

    def test_ascii_separator_special_char(self):
        assert slugify("foo bar", separator="*") == "foo*bar"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" -> "nihao"
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" -> "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore=["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_and_ascii(self):
        # "你好, world!", ignore=["你"] => "你hao-world"
        assert slugify("你好, world!", ignore=["你"]) == "你hao-world"

    def test_unicode_with_combining_marks(self):
        # "Café" (é = 233) => "Cafe" -> "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_ignored(self):
        # "你好世界", ignore=["你", "界"] => "你haoshi界"
        assert slugify("你好世界", ignore=["你", "界"]) == "你haoshi界"

    def test_unicode_with_punctuation_and_ignore(self):
        # "你,好!" ignore=["你"] => "你hao"
        assert slugify("你,好!", ignore=["你"]) == "你hao"

    def test_unicode_with_separator_and_ignore(self):
        # "你好 世界", separator="_", ignore=["你"] => "你hao_shijie"
        assert slugify("你好 世界", separator="_", ignore=["你"]) == "你hao_shijie"

    def test_unicode_with_truncate(self):
        # "你好 世界", truncate=6 => "nihao"
        assert slugify("你好 世界", truncate=6) == "nihao"

    def test_unicode_with_truncate_and_separator(self):
        # "你好 世界", separator="_", truncate=7 => "nihao"
        assert slugify("你好 世界", separator="_", truncate=7) == "nihao"

    def test_unicode_with_truncate_too_small(self):
        # "你好 世界", truncate=1 => None
        assert slugify("你好 世界", truncate=1) is None

    def test_unicode_with_only_ignored(self):
        # "你你你", ignore=["你"] => "你你你"
        assert slugify("你你你", ignore=["你"]) == "你你你"

    def test_unicode_with_only_ignored_and_truncate(self):
        # "你你你", ignore=["你"], truncate=2 => "你你"
        assert slugify("你你你", ignore=["你"], truncate=2) == "你你"

class TestSlugifyEdgeCases:
    def test_mixed_language(self):
        # "你好, world!" => "nihao-world"
        assert slugify("你好, world!") == "nihao-world"

    def test_mixed_language_with_ignore(self):
        # "你好, world!", ignore=["你"] => "你hao-world"
        assert slugify("你好, world!", ignore=["你"]) == "你hao-world"

    def test_separator_not_alphanumeric(self):
        # "foo bar", separator="*" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_multiple_chars(self):
        # "foo bar baz", separator="--" => "foo--bar--baz"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_with_truncate(self):
        # "foo bar baz", separator="--", truncate=7 => "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=7) == "foo--bar"

    def test_ignore_list_and_string_equivalence(self):
        # "你好世界", ignore="你" vs ignore=["你"]
        result1 = slugify("你好世界", ignore="你")
        result2 = slugify("你好世界", ignore=["你"])
        assert result1 == result2

    def test_ignore_multiple_characters(self):
        # "你好世界", ignore=["你", "世"] => "你好jie"
        assert slugify("你好世界", ignore=["你", "世"]) == "你好jie"

    def test_truncate_removes_all(self):
        # "foo bar", truncate=1 => None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_exact_word(self):
        # "foo bar", truncate=3 => "foo"
        assert slugify("foo bar", truncate=3) == "foo"

    def test_truncate_exact_separator(self):
        # "foo bar", truncate=4 => "foo"
        assert slugify("foo bar", truncate=4) == "foo"

    def test_truncate_with_ignored(self):
        # "你 foo bar", ignore=["你"], truncate=5 => "你-foo"
        assert slugify("你 foo bar", ignore=["你"], truncate=5) == "你-foo"

    def test_truncate_with_ignored_only(self):
        # "你你你", ignore=["你"], truncate=1 => "你"
        assert slugify("你你你", ignore=["你"], truncate=1) == "你"

class TestSlugifyInputValidation:
    def test_non_utf8_input(self):
        # Should not raise, as Python 3 str is always Unicode
        assert slugify("abc") == "abc"

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_integer_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_as_non_iterable(self):
        # ignore as int should raise
        with pytest.raises(TypeError):
            slugify("foo", ignore=1)

    def test_separator_as_int(self):
        with pytest.raises(TypeError):
            slugify("foo", separator=1)

    def test_truncate_as_str(self):
        with pytest.raises(TypeError):
            slugify("foo", truncate="5")