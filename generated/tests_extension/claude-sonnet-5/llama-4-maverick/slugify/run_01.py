"""
Comprehensive pytest test cases for the slugify function.

These tests assume the implementation is located in 'implementation.py'
in the same directory, and that a 'slugify_data.json' file exists in the
working directory (as required by the implementation for transliteration).
"""
import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure that slugify_data.json exists in the working directory.
    If it doesn't exist, create a minimal version with the mappings
    needed for the tests (based on the specification example).
    This fixture won't overwrite an existing file.
    """
    filename = "slugify_data.json"
    created = False
    if not os.path.exists(filename):
        data = {
            "20320": "Ni ",
            "22909": "Hao ",
            "19990": "Shi ",
            "231": "jie",   # placeholder, not strictly accurate but not used unless required
            "233": "e",
        }
        # More accurate minimal mapping for tests below:
        data = {
            "20320": "Ni ",   # 你
            "22909": "Hao ",  # 好
            "19990": "Shi ",  # 世
            "30028": "Jie ",  # 界
            "233": "e",       # é
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True
    yield
    if created:
        try:
            os.remove(filename)
        except OSError:
            pass


class TestBasicSlugify:
    """Tests for basic slugify behavior with default options."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_removes_punctuation(self):
        assert slugify("Madam, I'm Adam") == "madam-im-adam"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace_collapsed(self):
        assert slugify("foo    bar") == "foo-bar"

    def test_default_separator_is_hyphen(self):
        result = slugify("one two three")
        assert result == "one-two-three"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_numbers_preserved(self):
        assert slugify("Item 123") == "item-123"

    def test_mixed_alphanumeric(self):
        assert slugify("Room 42B") == "room-42b"


class TestSeparatorOption:
    """Tests for the separator customization option."""

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multiple_words(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_custom_separator_dot(self):
        assert slugify("foo bar", separator=".") == "foo.bar"


class TestLowercaseOption:
    """Tests for the lowercase customization option."""

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true_default(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_lowercase_false_with_all_lower_input(self):
        assert slugify("already lower", lowercase=False) == "already-lower"

    def test_lowercase_false_with_all_upper_input(self):
        assert slugify("ALL UPPER", lowercase=False) == "ALL-UPPER"


class TestTruncateOption:
    """Tests for the truncate customization option."""

    def test_truncate_basic(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        # "call" is 4 chars, fits exactly within truncate=4
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_no_words_fit_returns_none(self):
        # truncate=1 cannot fit any word plus separator logic
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_very_small_value_two(self):
        result = slugify("hello world", truncate=2)
        # "hello" doesn't fit in 2 chars; expect None or empty-based result
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string(self):
        result = slugify("hello world", truncate=100)
        assert result == "hello-world"

    def test_truncate_does_not_break_words(self):
        result = slugify("one two three four", truncate=8)
        # Should only contain complete words
        assert "-" not in result[-1] if result else True
        for word in result.split("-"):
            assert word in ("one", "two", "three", "four")

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three", separator="_", truncate=7)
        assert result == "one_two"


class TestIgnoreOption:
    """Tests for the ignore customization option."""

    def test_ignore_list_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_single_char(self):
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_string_multiple_chars(self):
        result = slugify("a+b=c", ignore="+=")
        assert "+" in result
        assert "=" in result

    def test_ignore_none_default(self):
        result = slugify("hello@world")
        assert "@" not in result

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_character_not_present_in_input(self):
        result = slugify("hello world", ignore=["#"])
        assert result == "hello-world"


class TestEdgeCases:
    """Tests for known edge cases described in the specification."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_only_special_characters_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_single_word(self):
        assert slugify("hello") == "hello"

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_accented_characters(self):
        result = slugify("café")
        assert result == "cafe"

    def test_string_with_only_ignored_chars_and_punctuation(self):
        # if ignore chars are the only valid characters remaining
        result = slugify("!!!@@@", ignore=["@"])
        # depending on implementation, punctuation removed, ignored preserved
        assert result == "@@@" or result is None

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_string_with_newlines(self):
        result = slugify("hello\nworld")
        assert result == "hello-world"

    def test_string_with_tabs(self):
        result = slugify("hello\tworld")
        assert result == "hello-world"


class TestCombinedOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_with_separator(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_with_lowercase_false(self):
        result = slugify("Call Me Maybe", truncate=10, lowercase=False)
        assert result == "Call-Me"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"

    def test_ignore_with_custom_separator(self):
        result = slugify("hello@world foo", ignore=["@"], separator="_")
        assert result == "hello@world_foo"

    def test_all_options_combined(self):
        result = slugify(
            "Hello@World Foo Bar",
            separator="_",
            lowercase=False,
            truncate=20,
            ignore=["@"],
        )
        assert result is not None
        assert "@" in result
        assert "_" in result

    def test_truncate_with_separator_and_ignore(self):
        result = slugify(
            "foo@bar baz qux",
            separator="-",
            truncate=11,
            ignore=["@"],
        )
        assert result is not None
        assert "@" in result


class TestReturnType:
    """Tests validating the return type contract of the function."""

    def test_returns_string_for_valid_input(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicitly(self):
        result = slugify("")
        assert result is None
        assert type(result) is type(None)


class TestSpecificationExamples:
    """Direct tests based on the examples provided in the specification."""

    def test_example_hello_world(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_example_madam_adam_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_example_studly_caps_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_example_call_me_maybe_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_example_chinese_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"