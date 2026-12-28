"""
Comprehensive pytest test suite for the slugify implementation.

Since the implementation loads a "slugify_data.json" file from the working
directory, we mock `load_transliteration_data` (via mocking `open`/`json.load`
or by patching the function directly) to control the transliteration data
used in tests, ensuring deterministic and isolated tests.
"""

import json
import pytest
from unittest.mock import patch, mock_open

import implementation
from implementation import slugify


@pytest.fixture
def sample_transliteration_data():
    """Provides a sample transliteration lookup dictionary."""
    return {
        "20320": "Ni ",   # 你
        "22909": "Hao ",  # 好
        "233": "e",       # é
        "27993": "shi ",  # 世 (approx placeholder)
        "30028": "jie ",  # 界 (approx placeholder)
    }


@pytest.fixture(autouse=True)
def mock_transliteration_load(sample_transliteration_data):
    """
    Automatically patch load_transliteration_data for all tests
    so no actual file I/O occurs.
    """
    with patch.object(
        implementation,
        "load_transliteration_data",
        return_value=sample_transliteration_data,
    ):
        yield


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"

    def test_default_lowercase_true(self):
        result = slugify("FOO BAR")
        assert result == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_single_character(self):
        assert slugify("a") == "a"

    def test_numbers_only(self):
        assert slugify("12345") == "12345"

    def test_mixed_numbers_and_letters(self):
        assert slugify("abc123") == "abc123"


class TestSlugifyTransliteration:
    def test_chinese_transliteration_without_ignore(self):
        # 你好 => "ni hao " -> normalized -> "ni-hao"
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character_transliteration(self):
        # é -> "e"
        result = slugify("café")
        assert result == "cafe"

    def test_ignore_preserves_specified_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_with_string_argument(self):
        # ignore can be provided as a string of characters
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        result = slugify("hello world", separator="_")
        assert result == "hello_world"

    def test_empty_separator(self):
        result = slugify("hello world", separator="")
        assert result == "helloworld"

    def test_multi_char_separator(self):
        result = slugify("hello world", separator="--")
        assert result == "hello--world"


class TestSlugifyTruncate:
    def test_truncate_removes_trailing_word_that_does_not_fit(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_large_value_no_effect(self):
        result = slugify("Call me maybe", truncate=100)
        assert result == "call-me-maybe"

    def test_truncate_very_small_value_returns_none_or_empty_word(self):
        # With truncate=1, likely no words fit given separator length +1
        result = slugify("Call me maybe", truncate=1)
        assert result is None or result == ""

    def test_truncate_two_value(self):
        result = slugify("Call me maybe", truncate=2)
        # Even short words like "me" might not fit depending on logic;
        # this asserts the function doesn't crash and returns str or None
        assert result is None or isinstance(result, str)

    def test_truncate_exact_fit(self):
        # "call" has length 4; truncate=4 should fit exactly one word only
        result = slugify("call me", truncate=4)
        assert result == "call"


class TestSlugifyLowercaseOption:
    def test_lowercase_true_default_applied(self):
        result = slugify("HELLO WORLD")
        assert result == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        result = slugify("HELLO World", lowercase=False)
        assert result == "HELLO-World"


class TestSlugifyPunctuationRemoval:
    def test_removes_exclamation_marks(self):
        assert slugify("Wow!!!") == "wow"

    def test_removes_question_marks(self):
        assert slugify("Really?") == "really"

    def test_removes_commas_and_periods(self):
        assert slugify("Hello, World.") == "hello-world"

    def test_removes_special_symbols(self):
        assert slugify("Price: $100 @ 50% off!") == "price-100-50-off"


class TestSlugifyIgnoreOption:
    def test_ignore_empty_list_default(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"

    def test_ignore_special_character(self):
        result = slugify("C++ programming", ignore=["+"])
        assert result == "c++-programming".lower()

    def test_ignore_multiple_special_characters(self):
        result = slugify("A&B@C", ignore=["&", "@"])
        assert result == "a&b@c".lower()


class TestSlugifyReturnTypeAndNone:
    def test_returns_string_type_on_success(self):
        result = slugify("valid string")
        assert isinstance(result, str)

    def test_returns_none_type_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_none_for_only_ignored_absent_chars(self):
        # Punctuation not in ignore list, nothing alnum present
        result = slugify("...", ignore=["#"])
        assert result is None


class TestSlugifyMixedLanguage:
    def test_mixed_language_partial_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_mixed_ascii_and_unicode(self):
        result = slugify("hello 你好")
        assert result == "hello-ni-hao"


class TestSlugifyIntegrationWithFileLoad:
    """
    Verifies that slugify calls load_transliteration_data, ensuring the
    contract with the external JSON file lookup is respected structurally,
    even though we mock its return value in other tests.
    """

    def test_load_transliteration_data_invoked(self):
        with patch.object(
            implementation,
            "load_transliteration_data",
            return_value={"233": "e"},
        ) as mock_loader:
            result = slugify("café")
            mock_loader.assert_called_once_with("slugify_data.json")
            assert result == "cafe"

    def test_load_transliteration_data_reads_json_file(self):
        """
        Test the actual load_transliteration_data function using a mocked
        file open, ensuring JSON parsing works correctly.
        """
        sample_json = json.dumps({"233": "e"})
        with patch("builtins.open", mock_open(read_data=sample_json)):
            data = implementation.load_transliteration_data("slugify_data.json")
            assert data == {"233": "e"}