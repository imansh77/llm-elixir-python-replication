# test_slugify.py

import pytest
import json
import os

from implementation import slugify

import builtins

import unicodedata

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the working directory with
    representative mappings for test coverage.
    """
    data = {
        # Chinese
        str(ord("你")): "Ni",
        str(ord("好")): "Hao",
        str(ord("世")): "Shi",
        str(ord("界")): "Jie",
        # Accented Latin
        str(ord("é")): "e",
        str(ord("ü")): "u",
        str(ord("ñ")): "n",
        # Cyrillic
        str(ord("Д")): "D",
        str(ord("ж")): "zh",
        # Emoji (should be removed)
        str(ord("😀")): "",
    }
    file_path = tmp_path / "slugify_data.json"
    file_path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    yield


class TestSlugifyBasicBehavior:
    def test_ascii_letters_and_spaces(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!...") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_separator_option(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accented_latin(self):
        # "Café München" => "cafe-munchen"
        assert slugify("Café München") == "cafe-munchen"

    def test_unicode_with_cyrillic(self):
        # "Джон" => "dzhon"
        assert slugify("Джон") == "dzhon"

    def test_emoji_removed(self):
        # "Hello 😀" => "hello"
        assert slugify("Hello 😀") == "hello"

    def test_mixed_language(self):
        # "你好, Café!" => "ni-hao-cafe"
        assert slugify("你好, Café!") == "ni-hao-cafe"

    def test_only_ignored_characters_returns_none(self):
        assert slugify("!!!", ignore="!") is None

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            slugify(123)


class TestSlugifyIgnoreOption:
    def test_ignore_single_character(self):
        # "你好" with ignore="你" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_multiple_characters_list(self):
        # "你好，世界" with ignore=["你", "好"] => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_multiple_characters_str(self):
        # "你好" with ignore="你好" => "你好"
        assert slugify("你好", ignore="你好") == "你好"

    def test_ignore_punctuation(self):
        # "foo,bar" with ignore="," => "foo,bar"
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_separator_character(self):
        # "foo-bar" with ignore="-" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_and_separator_overlap(self):
        # "foo-bar" with ignore="-" and separator="_" => "foo-bar"
        assert slugify("foo-bar", ignore="-", separator="_") == "foo-bar"

    def test_ignore_accented_character(self):
        # "Café" with ignore="é" => "caf-é"
        assert slugify("Café", ignore="é") == "caf-é"

    def test_ignore_unicode_and_ascii(self):
        # "你好, world!" with ignore=["你", "!"] => "你-hao-world!"
        assert slugify("你好, world!", ignore=["你", "!"]) == "你-hao-world!"


class TestSlugifyTruncateOption:
    def test_truncate_exact_fit(self):
        # "call me maybe" with truncate=12 => "call-me-maybe"
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter_than_first_word(self):
        # "hello world" with truncate=2 => None (no word fits)
        assert slugify("hello world", truncate=2) is None

    def test_truncate_just_fits_one_word(self):
        # "hello world" with truncate=5 => "hello"
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_cuts_at_separator(self):
        # "call me maybe" with truncate=10 => "call-me"
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_with_separator_length(self):
        # "foo bar baz" with truncate=7 => "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_ignore(self):
        # "你好，世界" with ignore=["你"], truncate=5 => "你-hao"
        assert slugify("你好，世界", ignore=["你"], truncate=5) == "你-hao"

    def test_truncate_with_separator_empty(self):
        # "foo bar baz" with separator="", truncate=6 => "foobar"
        assert slugify("foo bar baz", separator="", truncate=6) == "foobar"

    def test_truncate_removes_all(self):
        # "foo bar" with truncate=1 => None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_with_long_separator(self):
        # "foo bar baz" with separator="--", truncate=9 => "foo--bar"
        assert slugify("foo bar baz", separator="--", truncate=9) == "foo--bar"


class TestSlugifyEdgeCases:
    def test_separator_is_space(self):
        # "foo bar" with separator=" " => "foo bar"
        assert slugify("foo bar", separator=" ") == "foo bar"

    def test_separator_is_unicode(self):
        # "foo bar" with separator="★" => "foo★bar"
        assert slugify("foo bar", separator="★") == "foo★bar"

    def test_input_with_tabs_and_newlines(self):
        # "foo\tbar\nbaz" => "foo-bar-baz"
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_input_with_only_whitespace(self):
        assert slugify("   \t\n  ") is None

    def test_input_with_numbers(self):
        # "foo 123 bar" => "foo-123-bar"
        assert slugify("foo 123 bar") == "foo-123-bar"

    def test_input_with_mixed_case_and_numbers(self):
        # "Foo123 Bar456" => "foo123-bar456"
        assert slugify("Foo123 Bar456") == "foo123-bar456"

    def test_input_with_multiple_separators(self):
        # "foo--bar__baz" => "foo-bar-baz"
        assert slugify("foo--bar__baz") == "foo-bar-baz"

    def test_input_with_multiple_ignored_and_separators(self):
        # "foo--bar__baz" with ignore=["-", "_"] => "foo--bar__baz"
        assert slugify("foo--bar__baz", ignore=["-", "_"]) == "foo--bar__baz"

    def test_input_with_non_bmp_unicode(self):
        # "foo😀bar" => "foobar"
        assert slugify("foo😀bar") == "foobar"

    def test_input_with_combining_marks(self):
        # "Cafe\u0301" (Café with combining accent) => "cafe"
        assert slugify("Cafe\u0301") == "cafe"

    def test_input_with_surrogate_pairs(self):
        # "foo\U0001F600bar" (foo😀bar) => "foobar"
        assert slugify("foo\U0001F600bar") == "foobar"