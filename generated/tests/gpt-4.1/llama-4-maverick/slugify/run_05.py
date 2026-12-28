# test_slugify.py

import pytest
import json
import builtins
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture(scope="module")
def transliteration_data():
    # Example transliteration data for testing
    # 20320: 你, 22909: 好, 19990: 世, 30028: 界, 233: é
    return {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",  # ü
        "246": "o",  # ö
        "241": "n",  # ñ
    }

@pytest.fixture(autouse=True)
def patch_transliteration_data(transliteration_data):
    # Patch the open function to return our transliteration_data as JSON
    m = mock_open(read_data=json.dumps(transliteration_data))
    with patch("builtins.open", m):
        # Patch the module-level TRANSLITERATION_DATA
        with patch("implementation.TRANSLITERATION_DATA", transliteration_data):
            yield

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
        # "call-me" is 7, "maybe" is 5, so only "call-me" fits in 10
        assert slugify("Call me maybe", truncate=7) == "call-me"

    def test_ascii_truncate_too_small(self):
        # No word fits in 2 chars
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        # Only "call" fits in 4
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "NiHao" -> "nihao"
        assert slugify("你好") == "nihao"

    def test_unicode_transliteration_with_separator(self):
        # "你好 世界" => "NiHao ShiJie" -> "nihao-shijie"
        assert slugify("你好 世界") == "nihao-shijie"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" (comma is removed)
        assert slugify("你好，世界") == "nihao-shijie"

    def test_unicode_with_accented_chars(self):
        # "Café" -> "Cafe" -> "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accents(self):
        # "über" -> "uber"
        assert slugify("über") == "uber"

    def test_unicode_with_non_ascii_and_ascii(self):
        # "Hello 你好" -> "hello-nihao"
        assert slugify("Hello 你好") == "hello-nihao"

    def test_unicode_with_multiple_languages(self):
        # "Hola, 世界!" -> "hola-shijie"
        assert slugify("Hola, 世界!") == "hola-shijie"

    def test_unicode_with_ignored_characters(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shijie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shijie"

    def test_unicode_with_ignored_characters_str(self):
        # ignore as string
        assert slugify("你好，世界", ignore="你") == "你-hao-shijie"

    def test_unicode_with_ignored_and_separator(self):
        # ignore ["你"], separator "_"
        assert slugify("你好 世界", separator="_", ignore=["你"]) == "你_hao_shijie"

    def test_unicode_with_ignored_and_truncate(self):
        # "你好 世界", ignore ["你"], truncate=6
        # "你_hao" (你=1, _=1, hao=3, total=5, next word "shijie" would exceed 6)
        assert slugify("你好 世界", separator="_", ignore=["你"], truncate=6) == "你_hao"

    def test_unicode_with_non_transliterated_char(self):
        # "ñandú" -> "nandu"
        assert slugify("ñandú") == "nandu"

class TestSlugifyIgnoreOption:
    def test_ignore_punctuation(self):
        # "foo!bar" with ignore "!" should keep "!"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_multiple_punctuation(self):
        # "foo!bar?baz" with ignore ["!", "?"]
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ignore_separator_char(self):
        # If separator is "_", and ignore is "_", should keep underscores in input
        assert slugify("foo_bar_baz", separator="-", ignore="_") == "foo_bar_baz"

    def test_ignore_unicode_char(self):
        # "你好" with ignore "你"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_unicode_and_ascii(self):
        # "你好, world!" with ignore ["你", "!"]
        assert slugify("你好, world!", ignore=["你", "!"]) == "你-hao-world!"

    def test_ignore_empty_list(self):
        # Should behave as if ignore is not set
        assert slugify("foo!bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_string(self):
        # Should behave as if ignore is not set
        assert slugify("foo!bar", ignore="") == "foo-bar"

class TestSlugifyValidation:
    def test_non_string_input_int(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_non_string_input_none(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_non_string_input_list(self):
        with pytest.raises(TypeError):
            slugify(["foo", "bar"])

class TestSlugifySeparatorEdgeCases:
    def test_separator_is_alphanumeric(self):
        # Separator is "x"
        assert slugify("foo bar baz", separator="x") == "fooxbarxbaz"

    def test_separator_is_unicode(self):
        # Separator is "ü"
        assert slugify("foo bar", separator="ü") == "fooübar"

    def test_separator_is_punctuation(self):
        # Separator is "."
        assert slugify("foo bar", separator=".") == "foo.bar"

    def test_separator_is_space(self):
        # Separator is " "
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_long_string(self):
        # Separator is "--"
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

class TestSlugifyOutputNoneCases:
    def test_only_ignored_chars(self):
        # Input is only ignored chars, should return them
        assert slugify("!!!", ignore="!") == "!!!"

    def test_only_spaces(self):
        assert slugify("     ") is None

    def test_only_punctuation_and_spaces(self):
        assert slugify("  !!!  ") is None

    def test_truncate_removes_all(self):
        # "foo bar" with truncate=1, no word fits
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_removes_all_with_separator(self):
        # "foo bar" with separator="_", truncate=2, no word fits
        assert slugify("foo bar", separator="_", truncate=2) is None

class TestSlugifyComplexCases:
    def test_mixed_input_with_all_options(self):
        # "你好, Café! foo_bar", ignore=["你", "_"], separator=".", lowercase=False, truncate=12
        # Transliteration: "你hao Cafe foo_bar"
        # After ignore: "你hao Cafe foo_bar"
        # Remove punctuation: "你hao Cafe foo_bar"
        # Whitespace->".": "你hao.Cafe.foo_bar"
        # Lowercase: False
        # Truncate=12: "你hao.Cafe" (len=9), next word "foo_bar" would exceed 12
        assert slugify(
            "你好, Café! foo_bar",
            ignore=["你", "_"],
            separator=".",
            lowercase=False,
            truncate=12,
        ) == "你hao.Cafe"

    def test_long_unicode_string(self):
        # "你好 世界 你好 世界" -> "nihao-shijie-nihao-shijie"
        assert slugify("你好 世界 你好 世界") == "nihao-shijie-nihao-shijie"

    def test_long_unicode_string_truncate(self):
        # "你好 世界 你好 世界", truncate=12
        # "nihao-shijie" (11), next word "nihao" would exceed 12
        assert slugify("你好 世界 你好 世界", truncate=12) == "nihao-shijie"

    def test_ignore_and_truncate_removes_all(self):
        # "foo bar", ignore=" ", truncate=1, only " " is preserved, but not a word
        assert slugify("foo bar", ignore=" ", truncate=1) is None