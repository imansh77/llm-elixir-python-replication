import json
import pytest
from pathlib import Path
from unittest.mock import patch, mock_open

from implementation import slugify


@pytest.fixture
def sample_translit_data():
    """Sample transliteration data mimicking slugify_data.json contents."""
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "22990": "shi ",
        "30028": "jie ",
    }


@pytest.fixture(autouse=True)
def mock_slugify_data(sample_translit_data):
    """
    Automatically mock the slugify_data.json file loading for all tests,
    ensuring deterministic behavior without depending on external files.
    """
    with patch.object(Path, "exists", return_value=True):
        with patch(
            "builtins.open",
            mock_open(read_data=json.dumps(sample_translit_data)),
        ):
            yield


class TestSlugifyBasic:
    """Basic functionality tests for slugify."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_removes_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserves_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_basic_words_joined_with_default_separator(self):
        assert slugify("foo bar") == "foo-bar"


class TestSlugifyWhitespace:
    """Tests for whitespace handling."""

    def test_leading_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_input_returns_none(self):
        assert slugify("     ") is None


class TestSlugifyEmptyAndInvalidInputs:
    """Edge cases for empty or invalid inputs."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_none_like_empty_input(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_only_symbols_returns_none(self):
        assert slugify("@#$%^&*()") is None


class TestSlugifySeparator:
    """Tests around custom separators."""

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator_removes_spaces_entirely(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_custom_multi_character_separator(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_repeated_separators_collapsed(self):
        # Multiple spaces should not produce multiple separators
        assert slugify("Hello    World", separator="-") == "hello-world"


class TestSlugifyTruncate:
    """Tests for truncation behavior."""

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_length_fit(self):
        result = slugify("Call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_zero_ignored(self):
        # truncate=0 should not apply truncation based on `> 0` check
        result = slugify("Hello World", truncate=0)
        assert result == "hello-world"

    def test_truncate_none_no_effect(self):
        assert slugify("Hello World", truncate=None) == "hello-world"

    def test_truncate_larger_than_string_no_effect(self):
        assert slugify("Hi", truncate=100) == "hi"

    def test_truncate_negative_ignored(self):
        result = slugify("Hello World", truncate=-5)
        assert result == "hello-world"


class TestSlugifyIgnore:
    """Tests for the ignore option preserving specific characters."""

    def test_ignore_chinese_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_behaves_like_no_ignore(self):
        result = slugify("你好，世界", ignore=[])
        assert result == "ni-hao-shi-jie"

    def test_ignore_none_default(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_ignore_special_character_preserved(self):
        result = slugify("foo@bar", ignore=["@"])
        assert "@" in result

    def test_ignore_character_not_present_in_string(self):
        result = slugify("Hello World", ignore=["#"])
        assert result == "hello-world"


class TestSlugifyTransliteration:
    """Tests for Unicode transliteration using the lookup map."""

    def test_transliterate_accented_e(self):
        result = slugify("café")
        assert result == "cafe"

    def test_transliterate_chinese_characters(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_transliterate_mixed_language(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unmapped_unicode_char_passthrough_or_removed(self):
        # Characters not in map and not alphanumeric ASCII should be handled
        # gracefully (either removed or kept depending on \w matching).
        result = slugify("emoji😀test")
        assert result is not None
        assert "test" in result


class TestSlugifyMissingDataFile:
    """Tests for behavior when slugify_data.json is missing."""

    def test_missing_file_falls_back_gracefully(self):
        with patch.object(Path, "exists", return_value=False):
            result = slugify("Hello World")
            assert result == "hello-world"

    def test_missing_file_with_unicode_no_transliteration(self):
        with patch.object(Path, "exists", return_value=False):
            result = slugify("café")
            # Without translit map, 'é' should not become 'e' explicitly,
            # but should still produce some slug (é kept or removed).
            assert result is not None


class TestSlugifyCasing:
    """Tests for casing behavior."""

    def test_lowercase_default_applied(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_mixed_case_with_lowercase_true(self):
        assert slugify("MiXeD CaSe") == "mixed-case"


class TestSlugifyCombinedOptions:
    """Tests combining multiple options together."""

    def test_separator_and_truncate_combined(self):
        result = slugify("one two three four", separator="_", truncate=7)
        assert result == "one_two"

    def test_ignore_and_lowercase_false_combined(self):
        result = slugify("Foo@Bar", ignore=["@"], lowercase=False)
        assert result == "Foo@Bar"

    def test_ignore_and_truncate_combined(self):
        result = slugify("你好 world", ignore=["你", "好"], truncate=5)
        assert result is not None

    def test_all_options_combined(self):
        result = slugify(
            "Héllo Wörld",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result or result.isalnum()


class TestSlugifyPunctuationHandling:
    """Additional punctuation edge cases."""

    def test_multiple_punctuation_marks_removed(self):
        assert slugify("Wait... what?!") == "wait-what"

    def test_hyphenated_word_preserved_as_separate_words(self):
        result = slugify("well-known fact")
        assert result is not None
        assert "well" in result and "known" in result and "fact" in result

    def test_numbers_preserved(self):
        assert slugify("Top 10 Lists") == "top-10-lists"

    def test_underscore_treated_as_word_character(self):
        # underscore is matched by \w in regex, so should remain distinct
        result = slugify("foo_bar baz")
        assert result is not None


class TestSlugifyReturnType:
    """Tests confirming return type correctness."""

    def test_returns_string_on_success(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicit(self):
        result = slugify("")
        assert result is None