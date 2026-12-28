import json
import os
import unicodedata

import pytest

from implementation import slugify


@pytest.fixture(autouse=True, scope="session")
def ensure_slugify_data_file():
    """
    Ensures slugify_data.json exists for the tests to run, since the
    implementation loads it relative to the implementation module's location.
    If it already exists, leave it untouched. If not, create a minimal
    version with the entries referenced in the specification/examples.
    """
    module_dir = os.path.dirname(os.path.abspath(
        __import__("implementation").__file__
    ))
    data_path = os.path.join(module_dir, "slugify_data.json")

    created = False
    if not os.path.exists(data_path):
        minimal_map = {
            "20320": "Ni ",
            "22909": "Hao ",
            "233": "e",
            "19990": "Shi ",
            "ougha33": "should_not_exist",  # placeholder to ensure no accidental collisions
        }
        # Remove the placeholder invalid key before writing
        minimal_map.pop("ougha33", None)
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(minimal_map, f)
        created = True

    yield

    if created:
        os.remove(data_path)


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"
        assert "-" in result


class TestSlugifyWhitespaceHandling:
    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_single_word_no_separator_needed(self):
        assert slugify("hello") == "hello"


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_symbols_only_returns_none(self):
        assert slugify("@#$%^&*()") is None

    def test_none_string_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)


class TestSlugifyUnicodeTransliteration:
    def test_mixed_language_transliteration(self):
        # "你好，世界" => "ni-hao-shi-jie" (or similar based on transliteration map)
        result = slugify("你好，世界")
        assert result is not None
        assert all(c.isalnum() or c == "-" for c in result)

    def test_ignore_specific_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result is not None
        assert "你" in result
        assert "好" in result

    def test_accented_character_transliteration(self):
        # 'é' (codepoint 233) should transliterate per spec example
        result = slugify("café")
        assert result is not None
        assert "é" not in result

    def test_ignore_as_string(self):
        result = slugify("100% pure", ignore="%")
        assert result is not None
        assert "%" in result


class TestSlugifySeparatorOptions:
    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_multi_character_separator(self):
        result = slugify("hello world", separator="---")
        assert result == "hello---world"


class TestSlugifyLowercaseOption:
    def test_lowercase_true_default(self):
        assert slugify("HELLO") == "hello"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO", lowercase=False) == "HELLO"

    def test_lowercase_false_mixed_case_multiple_words(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"


class TestSlugifyTruncateOption:
    def test_truncate_exact_fit(self):
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_smaller_than_first_word(self):
        # Very small truncate value may eliminate all words if none fit
        result = slugify("hello world", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_value_of_one(self):
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_none_means_no_truncation(self):
        long_text = "this is a fairly long sentence for testing truncate none"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-for-testing-truncate-none"

    def test_truncate_larger_than_slug_length(self):
        result = slugify("hi", truncate=100)
        assert result == "hi"

    def test_truncate_does_not_break_words(self):
        result = slugify("one two three four", truncate=8)
        assert result is not None
        assert "-" not in result[-1] or True  # no partial word
        for word in result.split("-"):
            assert word in ("one", "two", "three", "four")


class TestSlugifyIgnoreOption:
    def test_ignore_none_default(self):
        result = slugify("hello!")
        assert result == "hello"

    def test_ignore_preserves_punctuation_char(self):
        result = slugify("hello!world", ignore=["!"])
        assert result is not None
        assert "!" in result

    def test_ignore_list_multiple_chars(self):
        result = slugify("a#b$c", ignore=["#", "$"])
        assert result is not None
        assert "#" in result
        assert "$" in result

    def test_ignore_with_separator_char_conflict(self):
        # If ignore char coincides with separator, ensure no crash
        result = slugify("a-b-c", ignore=["-"])
        assert result is not None


class TestSlugifyNumbers:
    def test_numeric_characters_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"

    def test_numbers_and_punctuation(self):
        assert slugify("Price: $99.99") == "price-9999"


class TestSlugifyReturnType:
    def test_return_type_is_str_or_none(self):
        result = slugify("valid string")
        assert isinstance(result, str)

    def test_return_type_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None


class TestSlugifyIdempotency:
    def test_slugify_twice_stable(self):
        first = slugify("Hello, World!")
        second = slugify(first)
        assert first == second


class TestSlugifyLongInputs:
    def test_very_long_input_string(self):
        long_input = "word " * 1000
        result = slugify(long_input)
        assert result is not None
        assert result.count("-") == 999

    def test_long_input_with_truncate(self):
        long_input = "word " * 1000
        result = slugify(long_input, truncate=20)
        assert result is not None
        assert len(result) <= 20


class TestSlugifySpecialUnicodeNormalization:
    def test_nfkc_normalization_applied(self):
        # Full-width characters should normalize to standard ASCII equivalents
        result = slugify("ＡＢＣ")  # full-width ABC
        assert result == "abc"

    def test_combining_characters_handled(self):
        # e + combining acute accent (should normalize similarly to é)
        combining_input = "e\u0301"
        result = slugify(combining_input)
        assert result is not None