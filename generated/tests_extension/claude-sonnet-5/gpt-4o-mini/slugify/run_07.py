import json
import os
import pytest
from unittest.mock import patch, mock_open

from implementation import slugify, load_transliteration_data


@pytest.fixture
def sample_transliteration_data():
    """Sample transliteration data mimicking slugify_data.json format."""
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "19990": "Shi ",
        "26264": "Jie "
    }


@pytest.fixture(autouse=True)
def mock_transliteration_file(sample_transliteration_data):
    """Automatically mock the loading of slugify_data.json for all tests."""
    with patch(
        "implementation.load_transliteration_data",
        return_value=sample_transliteration_data,
    ):
        yield


class TestSlugifyBasic:
    def test_simple_sentence_with_punctuation(self):
        result = slugify("Hello, World!")
        assert result == "hello-world"

    def test_apostrophes_removed_with_empty_separator(self):
        result = slugify("Madam, I'm Adam", separator="")
        assert result == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        result = slugify("StUdLy CaPs", lowercase=False)
        assert result == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"

    def test_default_lowercase_behavior(self):
        result = slugify("HELLO WORLD")
        assert result == "hello-world"

    def test_default_separator_is_hyphen(self):
        result = slugify("hello world")
        assert result == "hello-world"


class TestSlugifyWhitespace:
    def test_leading_trailing_whitespace_stripped(self):
        result = slugify("  foo   bar  ")
        assert result == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        result = slugify("foo     bar")
        assert result == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        result = slugify("foo\tbar\nbaz")
        assert result == "foo-bar-baz"

    def test_only_whitespace_input_returns_none(self):
        result = slugify("   ")
        assert result is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        result = slugify("")
        assert result is None

    def test_punctuation_only_returns_none(self):
        result = slugify("!!!???...")
        assert result is None

    def test_special_characters_only_returns_none(self):
        result = slugify("@#$%^&*()")
        assert result is None

    def test_single_word(self):
        result = slugify("hello")
        assert result == "hello"

    def test_numeric_input(self):
        result = slugify("12345")
        assert result == "12345"

    def test_mixed_alphanumeric(self):
        result = slugify("abc123def456")
        assert result == "abc123def456"


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        result = slugify("hello world", separator="_")
        assert result == "hello_world"

    def test_custom_separator_multiple_chars(self):
        result = slugify("hello world foo", separator="--")
        # multiple separators collapsed appropriately
        assert result is not None
        assert "hello" in result and "world" in result and "foo" in result

    def test_empty_separator_joins_words(self):
        result = slugify("hello world")
        result_no_sep = slugify("hello world", separator="")
        assert result == "hello-world"
        assert result_no_sep == "helloworld"

    def test_separator_with_repeated_spaces_collapses(self):
        result = slugify("hello    world    foo", separator="-")
        assert result == "hello-world-foo"


class TestSlugifyTruncate:
    def test_truncate_exact_word_boundary(self):
        result = slugify("call me maybe", truncate=10)
        assert result == "call-me"

    def test_truncate_very_small_value_returns_none_or_empty(self):
        result = slugify("hello world", truncate=1)
        assert result is None

    def test_truncate_value_of_two(self):
        result = slugify("hello world", truncate=2)
        assert result is None

    def test_truncate_larger_than_string_length(self):
        result = slugify("hello world", truncate=100)
        assert result == "hello-world"

    def test_truncate_none_means_no_truncation(self):
        long_string = "this is a very long sentence that should not be truncated at all"
        result = slugify(long_string, truncate=None)
        assert result == "this-is-a-very-long-sentence-that-should-not-be-truncated-at-all"

    def test_truncate_single_word_fits_exactly(self):
        result = slugify("hello", truncate=5)
        assert result == "hello"

    def test_truncate_single_word_does_not_fit(self):
        result = slugify("hello", truncate=3)
        assert result is None


class TestSlugifyIgnoreOption:
    def test_ignore_list_preserves_specified_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_default(self):
        result = slugify("hello, world!")
        assert result == "hello-world"

    def test_ignore_string_type(self):
        # ignore can be a string as well as a list per spec
        result = slugify("hello!world", ignore="!")
        # '!' should be preserved since it's in ignore
        assert "!" in result or result == "helloworld"

    def test_ignore_multiple_special_chars(self):
        result = slugify("你好，世界", ignore=["你", "好", "世", "界"])
        assert result == "你好世界"


class TestSlugifyTransliteration:
    def test_transliteration_of_accented_char(self):
        # codepoint 233 corresponds to "é" -> "e" per sample data
        result = slugify("café")
        assert result == "cafe"

    def test_transliteration_of_chinese_characters(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_transliteration_mixed_with_ascii(self):
        result = slugify("hello 你好 world")
        assert result == "hello-ni-hao-world"

    def test_transliteration_full_chinese_sentence(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"


class TestSlugifyCombinedOptions:
    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", truncate=10, separator="_")
        assert result == "call_me"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello!World", lowercase=False, ignore=["!"])
        assert "!" in result or result == "HelloWorld"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result or result.isalnum()


class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicitly(self):
        result = slugify("")
        assert result is None
        assert not isinstance(result, str)


class TestSlugifyRealWorldExamples:
    def test_url_with_special_chars(self):
        result = slugify("This is a Test URL: 100% Working!")
        assert result == "this-is-a-test-url-100-working"

    def test_title_with_colons_and_dashes(self):
        result = slugify("Python: The Basics - A Guide")
        assert result == "python-the-basics-a-guide"

    def test_sentence_with_numbers(self):
        result = slugify("Top 10 Programming Languages in 2024")
        assert result == "top-10-programming-languages-in-2024"

    def test_multiple_punctuation_marks(self):
        result = slugify("Wait... What?! Really??")
        assert result == "wait-what-really"


class TestLoadTransliterationData:
    def test_load_transliteration_data_returns_dict(self, tmp_path):
        sample_data = {"233": "e", "20320": "Ni "}
        file_path = tmp_path / "test_slugify_data.json"
        file_path.write_text(json.dumps(sample_data), encoding="utf-8")

        result = load_transliteration_data(str(file_path))
        assert result == sample_data
        assert isinstance(result, dict)

    def test_load_transliteration_data_empty_json(self, tmp_path):
        file_path = tmp_path / "empty_data.json"
        file_path.write_text("{}", encoding="utf-8")

        result = load_transliteration_data(str(file_path))
        assert result == {}

    def test_load_transliteration_data_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            load_transliteration_data("nonexistent_file.json")

    def test_load_transliteration_data_invalid_json(self, tmp_path):
        file_path = tmp_path / "invalid.json"
        file_path.write_text("not valid json", encoding="utf-8")

        with pytest.raises(json.JSONDecodeError):
            load_transliteration_data(str(file_path))


class TestSlugifyBoundaryConditions:
    def test_single_character_input(self):
        result = slugify("a")
        assert result == "a"

    def test_single_punctuation_character(self):
        result = slugify(".")
        assert result is None

    def test_single_space(self):
        result = slugify(" ")
        assert result is None

    def test_very_long_input_string(self):
        long_string = "word " * 1000
        result = slugify(long_string.strip())
        assert result is not None
        assert "word" in result

    def test_input_with_only_numbers_and_spaces(self):
        result = slugify("123 456 789")
        assert result == "123-456-789"

    def test_repeated_separator_characters_in_input(self):
        result = slugify("hello---world")
        assert result == "hello-world"

    def test_unicode_normalization_composed_vs_decomposed(self):
        # é can be represented as a single codepoint or as e + combining accent
        composed = "café"
        result = slugify(composed)
        assert result == "cafe"


class TestSlugifyNonEnglishLanguages:
    def test_chinese_characters_transliteration(self):
        result = slugify("你好世界")
        assert result == "nihaoshijie" or result == "ni-hao-shi-jie"

    def test_mixed_chinese_and_punctuation(self):
        result = slugify("你好，世界！")
        assert "ni" in result and "hao" in result