# test_slugify.py

import pytest
import json
import os

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    # Minimal transliteration data for test coverage
    data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "241": "n",       # ñ
    }
    file_path = os.path.join(os.getcwd(), "slugify_data.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    yield
    os.remove(file_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_exact(self):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_truncate_word_boundary(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_underscore(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multi(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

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

    def test_unicode_with_accented_letters(self):
        # "Café" => "cafe"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accents(self):
        # "über" => "uber"
        assert slugify("über") == "uber"

    def test_unicode_with_nonlatin(self):
        # "niño" => "nino"
        assert slugify("niño") == "nino"

    def test_unicode_with_separator_and_lowercase_false(self):
        # "你好 世界" => "Ni-Hao-Shi-Jie"
        assert slugify("你好 世界", lowercase=False) == "Ni-Hao-Shi-Jie"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # "你好，世界", ignore "你" => "你-hao-shi-jie"
        assert slugify("你好，世界", ignore="你") == "你-hao-shi-jie"

    def test_ignore_multiple_chars_list(self):
        # "你好，世界", ignore ["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self):
        # "foo,bar", ignore="," => "foo,bar"
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_unicode_and_ascii(self):
        # "你好, world!", ignore=["你", ","] => "你-hao-world"
        assert slugify("你好, world!", ignore=["你", ","]) == "你-hao-world"

    def test_ignore_with_truncate(self):
        # "你好，世界", ignore=["你", "好"], truncate=5 => "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"

    def test_ignore_with_separator(self):
        # "foo, bar", ignore=",", separator="_" => "foo,bar"
        assert slugify("foo, bar", ignore=",", separator="_") == "foo,bar"

class TestSlugifyEdgeCases:
    def test_truncate_too_small_for_any_word(self):
        # "hello world", truncate=2 => None
        assert slugify("hello world", truncate=2) is None

    def test_truncate_exactly_one_word(self):
        # "hello world", truncate=5 => "hello"
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_with_separator_length(self):
        # "foo bar baz", truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_separator_multi(self):
        # "foo bar baz", separator="__", truncate=9 => "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=9) == "foo__bar"

    def test_separator_is_digit(self):
        # "foo bar", separator="1" => "foo1bar"
        assert slugify("foo bar", separator="1") == "foo1bar"

    def test_separator_is_nonword(self):
        # "foo bar", separator="*" => "foo*bar"
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_ignore_separator_char(self):
        # "foo-bar", ignore="-", separator="_" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="_") == "foo-bar"

    def test_ignore_word_with_separator(self):
        # "foo-bar", ignore="bar", separator="_" => "foo_bar"
        assert slugify("foo-bar", ignore="bar", separator="_") == "foo_bar"

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # "你好" is valid UTF-8
        assert slugify("你好") == "ni-hao"

    def test_non_utf8_input(self):
        # All Python 3 str are unicode, so this is always valid
        assert slugify("abc") == "abc"

    def test_ignore_empty_list(self):
        # Should behave as if ignore is not set
        assert slugify("foo, bar", ignore=[]) == "foo-bar"

    def test_ignore_empty_string(self):
        # Should behave as if ignore is not set
        assert slugify("foo, bar", ignore="") == "foo-bar"

class TestSlugifySeparatorBehavior:
    def test_separator_strip(self):
        # Leading/trailing whitespace should not produce leading/trailing separator
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_separator_multiple_spaces(self):
        # Multiple spaces should not produce repeated separators
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_empty_string(self):
        # All words joined with no separator
        assert slugify("foo bar baz", separator="") == "foobarbaz"

class TestSlugifyReturnType:
    def test_returns_str(self):
        result = slugify("foo bar")
        assert isinstance(result, str)

    def test_returns_none_for_empty(self):
        assert slugify("") is None

    def test_returns_none_for_punctuation_only(self):
        assert slugify("!!!") is None