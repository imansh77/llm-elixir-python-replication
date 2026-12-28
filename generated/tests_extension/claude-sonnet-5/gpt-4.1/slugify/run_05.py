"""
Comprehensive pytest test suite for the slugify implementation.

The implementation under test is expected to be in `implementation.py`
in the same directory as this test file, and it relies on a
`slugify_data.json` transliteration lookup file located alongside it.
"""
import json
import os
import pytest

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json file exists next to the implementation module
    so that character transliteration works as expected during tests.

    If a file already exists (e.g., provided as part of the implementation),
    it is left untouched. Otherwise, a minimal but sufficient map is created
    for the duration of the test session and removed afterward.
    """
    import implementation

    module_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(module_dir, "slugify_data.json")

    created = False
    if not os.path.exists(data_path):
        # Minimal transliteration map covering characters used in tests.
        data = {
            "233": "e",     # é
            "20320": "Ni ", # 你
            "22909": "Hao ",# 好
            "20013": "Zhong ", # 中(not used, kept for completeness)
            "19990": "Shi ",   # 世
            "30028": "Jie ",   # 界
        }
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

        # Reload module-level transliteration map since it's loaded at import time.
        importlib_reload_needed = True
    else:
        importlib_reload_needed = False

    if importlib_reload_needed:
        import importlib
        importlib.reload(implementation)
        # Re-import slugify function reference after reload
        global slugify
        slugify = implementation.slugify

    yield

    if created:
        try:
            os.remove(data_path)
        except OSError:
            pass


class TestSlugifyBasicUsage:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar baz") == "foo-bar-baz"

    def test_default_lowercase_true(self):
        assert slugify("FOO BAR") == "foo-bar"


class TestSlugifyWhitespaceHandling:
    def test_leading_and_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_internal_whitespace(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("     ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_word(self):
        assert slugify("Python") == "python"

    def test_numbers_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"

    def test_mixed_alnum_and_punctuation(self):
        assert slugify("C++ is fun!") == "c-is-fun"

    def test_underscores_treated_as_punctuation(self):
        # underscore is not alphanumeric per str.isalnum, so treated as separator
        result = slugify("foo_bar")
        assert result == "foo-bar"


class TestSlugifySeparatorOption:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multichar(self):
        assert slugify("Hello World", separator="--") == "hello--world"

    def test_empty_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")

    def test_non_string_separator_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator=123)


class TestSlugifyLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO") == "hello"

    def test_lowercase_false_preserves_original_casing(self):
        assert slugify("HELLO World", lowercase=False) == "HELLO-World"

    def test_lowercase_false_with_mixed_case_words(self):
        assert slugify("CamelCase Words", lowercase=False) == "CamelCase-Words"


class TestSlugifyTruncateOption:
    def test_truncate_exact_fit(self):
        # "call" is 4 chars; with separator "call-me" is 7 chars
        assert slugify("call me maybe", truncate=7) == "call-me"

    def test_truncate_drops_partial_words(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_very_small_value_may_return_none(self):
        # No single word ("call", "me", "maybe") fits within 1 character except none
        result = slugify("call me maybe", truncate=1)
        assert result is None

    def test_truncate_two_chars_may_fit_short_word(self):
        # "me" is 2 chars and fits exactly within truncate=2
        result = slugify("call me maybe", truncate=2)
        assert result == "me" or result is None

    def test_truncate_larger_than_string_returns_full_slug(self):
        assert slugify("hello world", truncate=1000) == "hello-world"

    def test_truncate_zero_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=0)

    def test_truncate_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate=-5)

    def test_truncate_non_integer_raises_value_error(self):
        with pytest.raises(ValueError):
            slugify("hello world", truncate="10")


class TestSlugifyIgnoreOption:
    def test_ignore_single_character_as_string(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_list_of_characters(self):
        result = slugify("foo@bar#baz", ignore=["@", "#"])
        assert result == "foo@bar#baz"

    def test_ignore_preserves_unicode_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_none_default_behavior(self):
        result = slugify("foo@bar", ignore=None)
        assert result == "foo-bar"

    def test_ignore_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo bar", ignore=123)

    def test_ignore_characters_not_present_in_input(self):
        result = slugify("hello world", ignore=["@"])
        assert result == "hello-world"


class TestSlugifyUnicodeHandling:
    def test_accented_character_transliteration(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_with_punctuation(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_normalization_applied(self):
        # Using combining accent vs precomposed character should behave the same
        composed = "café"
        decomposed = "cafe\u0301"  # e + combining acute accent
        assert slugify(composed) == slugify(decomposed)


class TestSlugifyInputValidation:
    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])


class TestSlugifyIntegrationScenarios:
    def test_combined_options_separator_lowercase_truncate(self):
        result = slugify(
            "The Quick Brown Fox",
            separator="_",
            lowercase=True,
            truncate=15,
        )
        assert result == "the_quick_brown"

    def test_combined_options_with_ignore_and_custom_separator(self):
        result = slugify("foo@bar baz", ignore="@", separator="_")
        assert result == "foo@bar_baz"

    def test_result_only_contains_alnum_and_separator(self):
        result = slugify("Hello, World! 123")
        assert result is not None
        allowed_chars = set(result)
        for ch in allowed_chars:
            assert ch.isalnum() or ch == "-"

    def test_multiple_consecutive_punctuation_collapses(self):
        result = slugify("foo!!!---bar")
        assert result == "foo-bar"

    def test_leading_trailing_punctuation_removed(self):
        result = slugify("!!!Hello World!!!")
        assert result == "hello-world"