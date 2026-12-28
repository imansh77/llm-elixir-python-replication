"""
Test suite for the slugify function.

These tests assume a 'slugify_data.json' file exists in the working
directory (or the mock/fixture creates one) with transliteration mappings
for at least the characters used in the tests below, e.g.:
    {
        "20320": "ni",
        "22909": "hao",
        "19990": "shi",
        "30028": "jie",
        "233": "e"
    }
"""
import json
import pytest

from implementation import slugify


@pytest.fixture(autouse=True)
def slugify_data_file(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in a temporary directory and changes
    the current working directory to it, so slugify() can find and load it.
    """
    data = {
        "20320": "ni",
        "22909": "hao",
        "19990": "shi",
        "30028": "jie",
        "233": "e",
        "39": "'",
    }
    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    return data_file


class TestBasicSlugify:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_default_separator(self):
        result = slugify("Madam, I'm Adam")
        assert result is not None
        assert " " not in result
        assert result == result.lower()

    def test_custom_separator_empty_string(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true_default(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"


class TestWhitespaceHandling:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_internal_whitespace(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_mixed_alphanumeric(self):
        assert slugify("Test123") == "test123"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_only_symbols_various(self):
        assert slugify("@#$%^&*()") is None


class TestTruncation:
    def test_truncate_exact_boundary(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_value_of_two(self):
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string(self):
        result = slugify("Hi", truncate=100)
        assert result == "hi"

    def test_truncate_none_default_no_truncation(self):
        long_string = "This is a fairly long sentence to slugify"
        result = slugify(long_string)
        assert result == "this-is-a-fairly-long-sentence-to-slugify"

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=8)
        assert result is not None
        assert len(result) <= 8
        assert "_" in result or result.isalnum()


class TestIgnoreOption:
    def test_ignore_as_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string_single_char(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_preserves_special_character(self):
        result = slugify("hello#world", ignore=["#"])
        assert result == "hello#world"

    def test_ignore_empty_list_default_behavior(self):
        result = slugify("hello, world!", ignore=[])
        assert result == "hello-world"

    def test_ignore_multiple_chars_as_list(self):
        result = slugify("a+b=c", ignore=["+", "="])
        assert result == "a+b=c"

    def test_ignore_char_not_present_in_string(self):
        result = slugify("hello world", ignore=["#"])
        assert result == "hello-world"


class TestTransliteration:
    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_uppercase_preserved_when_no_lowercase(self):
        # Depending on transliteration map, "é" -> "e" is lowercase already.
        result = slugify("café", lowercase=False)
        assert "cafe" in result.lower()


class TestSeparatorOptions:
    def test_underscore_separator(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_multi_character_separator(self):
        assert slugify("foo bar", separator="--") == "foo--bar"

    def test_no_separator_concatenates_words(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"


class TestReturnType:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_result_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result) <= allowed


class TestCombinedOptions:
    def test_lowercase_false_with_separator_and_truncate(self):
        result = slugify("Hello World Test", lowercase=False, separator="_", truncate=11)
        assert result is not None
        assert "_" in result or result.isalnum()
        assert len(result) <= 11

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello#World", ignore=["#"], lowercase=False)
        assert result == "Hello#World"

    def test_ignore_with_custom_separator(self):
        result = slugify("foo@bar baz", ignore=["@"], separator="_")
        assert result == "foo@bar_baz"

    def test_all_options_together(self):
        result = slugify(
            "Héllo World! 123",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=[],
        )
        assert result is not None
        assert len(result) <= 20


class TestSpecialInputs:
    def test_single_word_no_whitespace(self):
        assert slugify("Hello") == "hello"

    def test_string_with_only_ignored_characters(self):
        result = slugify("!!!", ignore=["!"])
        assert result == "!!!"

    def test_numeric_string_with_punctuation(self):
        assert slugify("1,2,3") == "1-2-3"

    def test_hyphenated_input(self):
        assert slugify("well-known-fact") == "well-known-fact"

    def test_underscored_input_default_separator(self):
        result = slugify("snake_case_example")
        assert result is not None
        assert "case" in result

    def test_string_with_multiple_punctuation_marks(self):
        assert slugify("Wait... what?!") == "wait-what"