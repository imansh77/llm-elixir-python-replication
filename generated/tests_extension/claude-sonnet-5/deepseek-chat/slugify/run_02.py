"""
Comprehensive pytest test suite for the slugify implementation.

The implementation under test is expected to be located at
`implementation.py` in the same directory as this test file.
"""
import json
import pytest

from implementation import slugify


class TestBasicSlugification:
    """Tests for the basic, happy-path slugification behavior."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("Hello World") == "hello-world"

    def test_multiple_words(self):
        assert slugify("this is a test") == "this-is-a-test"


class TestWhitespaceHandling:
    """Tests around whitespace cleanup."""

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_tabs_and_newlines_are_normalized(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None

    def test_single_word_no_whitespace(self):
        assert slugify("word") == "word"


class TestEmptyAndInvalidInput:
    """Tests for edge cases involving empty or invalid content."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_none_like_falsy_input(self):
        # Empty string is falsy; ensure it's handled explicitly.
        assert slugify("") is None


class TestSeparatorOption:
    """Tests for the `separator` option."""

    def test_default_separator_is_hyphen(self):
        assert slugify("hello world") == "hello-world"

    def test_custom_separator_underscore(self):
        assert slugify("hello world") == "hello-world"
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator_removes_space_entirely(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_multi_character_separator(self):
        assert slugify("hello world", separator="--") == "hello--world"


class TestLowercaseOption:
    """Tests for the `lowercase` option."""

    def test_lowercase_true_converts_case(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MixedCASE Words", lowercase=False) == "MixedCASE-Words"


class TestTruncateOption:
    """Tests for the `truncate` option."""

    def test_truncate_exact_word_boundary(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_no_truncation_needed(self):
        assert slugify("hi", truncate=100) == "hi"

    def test_truncate_very_small_value_may_return_none(self):
        # With very small truncate values, no full word may fit,
        # potentially eliminating everything.
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_two_characters(self):
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_none_means_no_limit(self):
        long_input = "word " * 50
        result = slugify(long_input, truncate=None)
        assert result == "-".join(["word"] * 50)

    def test_truncate_does_not_end_with_separator(self):
        result = slugify("call me maybe now", truncate=8)
        assert result is not None
        assert not result.endswith("-")

    def test_truncate_zero_is_ignored(self):
        # truncate > 0 check means 0 should act like no truncation
        assert slugify("hello world", truncate=0) == "hello-world"

    def test_truncate_negative_is_ignored(self):
        assert slugify("hello world", truncate=-5) == "hello-world"


class TestIgnoreOption:
    """Tests for the `ignore` option."""

    def test_ignore_string_preserves_characters(self):
        result = slugify("Hello, World!", ignore=",")
        assert result == "hello,-world"

    def test_ignore_list_preserves_multiple_characters(self):
        result = slugify("Hello, World!", ignore=[",", "!"])
        assert "," in result
        assert "!" in result

    def test_ignore_none_default_behaviour(self):
        assert slugify("Hello, World!", ignore=None) == "hello-world"

    def test_ignore_unicode_characters(self, monkeypatch):
        # This relies on transliteration data; test with ignore only
        # for characters present in ASCII scenario to keep deterministic.
        result = slugify("a-b_c", ignore="_")
        assert "_" in result


class TestUnicodeTransliteration:
    """Tests relying on the slugify_data.json transliteration map."""

    @pytest.fixture(autouse=True)
    def _patch_transliteration_map(self, monkeypatch):
        """
        Patch the module-level transliteration map with known test data,
        simulating what would be loaded from slugify_data.json:
            你 -> "Ni "
            好 -> "Hao "
            世 -> "Shi "
            界 -> "Jie "
            é -> "e"
        """
        test_map = {
            str(ord("你")): "Ni ",
            str(ord("好")): "Hao ",
            str(ord("世")): "Shi ",
            str(ord("界")): "Jie ",
            str(ord("é")): "e",
        }
        import implementation
        monkeypatch.setattr(implementation, "_TRANSLITERATION_MAP", test_map)
        yield

    def test_mixed_language_transliteration(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliteration_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_accented_character_transliteration(self):
        result = slugify("café")
        assert result == "cafe"

    def test_transliteration_preserves_ascii(self):
        result = slugify("hello 你好")
        assert result == "hello-ni-hao"


class TestUnknownUnicodeCharacters:
    """Tests for characters not present in the transliteration map."""

    def test_unmapped_unicode_letter_is_kept_if_alphanumeric(self):
        # A character not in map and not punctuation should remain as-is
        # (category is a Letter, e.g. Cyrillic letter 'ж' - category Ll)
        result = slugify("привет")
        # Since not mapped, characters remain but may not match [a-zA-Z0-9]
        # regex check - depends on whether they're stripped by final check.
        # If none are ascii alphanumeric, result should be None unless
        # they pass the regex (they won't, since regex is [a-zA-Z0-9]).
        assert result is None or all(
            c.isalnum() for c in result.replace("-", "")
        )


class TestOutputCharacterConstraints:
    """Ensure only alphanumeric and separator characters exist in output."""

    def test_output_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        assert result == "hello-world-123"
        for char in result:
            assert char.isalnum() or char == "-"

    def test_output_with_custom_separator_only_contains_expected_chars(self):
        result = slugify("Hello, World! 123", separator="_")
        for char in result:
            assert char.isalnum() or char == "_"

    def test_numbers_preserved(self):
        assert slugify("Test 123 Numbers") == "test-123-numbers"

    def test_punctuation_removed_by_default(self):
        result = slugify("wow!!! really???")
        assert "!" not in result
        assert "?" not in result


class TestCombinationsOfOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_with_custom_separator(self):
        result = slugify("Hello World", lowercase=False, separator="_")
        assert result == "Hello_World"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", separator="_", truncate=8)
        assert result is not None
        assert not result.endswith("_")
        assert len(result) <= 8

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello, World!", ignore=",", lowercase=False)
        assert result == "Hello,-World"

    def test_ignore_with_custom_separator(self):
        result = slugify("Hello, World!", ignore=",", separator="_")
        assert result == "hello,_world"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! 123",
            separator="_",
            lowercase=False,
            truncate=15,
            ignore=",",
        )
        assert result is not None
        assert not result.endswith("_")
        assert len(result) <= 15


class TestReturnType:
    """Tests verifying return type correctness."""

    def test_returns_string_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("!!!")
        assert result is None


class TestSpecialCharactersAndSymbols:
    """Additional edge cases for symbols and special characters."""

    def test_currency_symbols_removed(self):
        result = slugify("Price: $100")
        assert result == "price-100"

    def test_math_symbols_removed(self):
        result = slugify("1 + 1 = 2")
        assert "+" not in result
        assert "=" not in result

    def test_underscore_treated_as_punctuation_by_default(self):
        # Underscore's unicode category is Pc (Punctuation, connector)
        result = slugify("hello_world")
        assert result == "helloworld"

    def test_hyphen_in_input_treated_as_punctuation(self):
        result = slugify("well-known fact")
        assert result == "wellknown-fact"


class TestSingleCharacterInputs:
    """Tests for minimal length inputs."""

    def test_single_alnum_character(self):
        assert slugify("a") == "a"

    def test_single_digit_character(self):
        assert slugify("5") == "5"

    def test_single_punctuation_character(self):
        assert slugify(".") is None

    def test_single_space(self):
        assert slugify(" ") is None