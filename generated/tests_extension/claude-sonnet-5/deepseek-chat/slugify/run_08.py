"""
Test suite for the slugify implementation.

These tests assume a 'slugify_data.json' file exists in the working
directory (as required by the specification), or they create one via a
fixture if not present, to ensure deterministic behavior.
"""
import json
import os
import re
import pytest
from pathlib import Path

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    Ensure a slugify_data.json file exists in the working directory for the
    duration of the test session. If one already exists, leave it untouched
    and just add nothing. If not, create a minimal one with entries needed
    for the tests (like Chinese characters and accented letters), and clean
    it up afterward.
    """
    data_path = Path("slugify_data.json")
    created = False

    if not data_path.exists():
        created = True
        data = {
            # 你 (Ni)
            "20320": "Ni ",
            # 好 (Hao)
            "22909": "Hao ",
            # 世 (Shi)
            "19990": "Shi ",
            # 界 (Jie)
            "30028": "Jie ",
            # é -> e
            "233": "e",
        }
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    yield

    if created:
        try:
            os.remove(data_path)
        except OSError:
            pass


class TestSlugifyBasic:
    """Basic happy-path tests based on the specification examples."""

    def test_simple_sentence_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("Hello World") == "hello-world"

    def test_default_separator_is_hyphen(self):
        result = slugify("foo bar")
        assert result == "foo-bar"
        assert "-" in result


class TestSlugifyWhitespace:
    """Tests around whitespace handling."""

    def test_leading_and_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestSlugifyEdgeCases:
    """Edge cases described in the specification."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_numbers_preserved(self):
        assert slugify("Room 101") == "room-101"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123XYZ") == "abc123xyz"


class TestSlugifyTruncate:
    """Tests for the truncate option."""

    def test_truncate_exact_boundary(self):
        result = slugify("Call me maybe", truncate=10)
        assert result == "call-me"
        assert len(result) <= 10

    def test_truncate_very_small_value_may_return_none(self):
        # With extremely small truncate values, no word may fit.
        result = slugify("Hello World", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_small_value_two(self):
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_larger_than_string(self):
        result = slugify("Hi there", truncate=1000)
        assert result == "hi-there"

    def test_truncate_none_means_no_limit(self):
        long_text = "This is a fairly long sentence to slugify"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-to-slugify"


class TestSlugifySeparator:
    """Tests for custom separator behavior."""

    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator_removes_spaces(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_character_separator(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"

    def test_separator_used_for_punctuation_replacement(self):
        result = slugify("Hello, World!", separator="_")
        assert result == "hello_world"


class TestSlugifyLowercase:
    """Tests for the lowercase option."""

    def test_lowercase_true_default(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MixedCase Words", lowercase=False) == "MixedCase-Words"


class TestSlugifyIgnore:
    """Tests for the ignore option."""

    def test_ignore_specific_characters_preserved(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_with_string_argument(self):
        # ignore can be a string, iterated as individual characters
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_none_transliterates_everything(self):
        result = slugify("你好")
        # Should be transliterated, not preserved.
        assert result != "你好"
        assert "ni" in result and "hao" in result

    def test_ignore_empty_list_behaves_like_no_ignore(self):
        result = slugify("Hello World", ignore=[])
        assert result == "hello-world"

    def test_ignore_punctuation_character(self):
        # Preserve exclamation marks explicitly.
        result = slugify("Hello!World", ignore=["!"])
        assert "!" in result


class TestSlugifyUnicodeTransliteration:
    """Tests for unicode transliteration handling."""

    def test_accented_character_transliterated(self):
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_normalization_applied(self):
        # NFKC normalization should handle fullwidth or composed forms.
        # Using a simple ASCII equivalent check to ensure no crash and valid output.
        result = slugify("Héllo Wörld")
        assert result is not None
        assert re.match(r"^[a-z0-9\-]+$", result)


class TestSlugifyReturnType:
    """Tests for the correct return type."""

    def test_returns_string_for_valid_input(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_returns_none_type_explicitly(self):
        assert slugify("") is None
        assert type(slugify("")) is type(None)


class TestSlugifyOutputFormat:
    """Tests ensuring output only contains allowed characters."""

    def test_output_only_alphanumeric_and_separator(self):
        result = slugify("Hello, World! 123 #test")
        assert re.match(r"^[a-z0-9\-]+$", result)

    def test_no_leading_trailing_separator(self):
        result = slugify("  Hello World!  ")
        assert not result.startswith("-")
        assert not result.endswith("-")

    def test_no_repeated_separators_from_punctuation(self):
        result = slugify("Hello,,,, World!!!!")
        assert "--" not in result


class TestSlugifyMisc:
    """Miscellaneous tests to cover additional scenarios."""

    def test_numbers_only_input(self):
        assert slugify("12345") == "12345"

    def test_string_with_underscores(self):
        result = slugify("hello_world")
        assert result is not None

    def test_string_with_hyphens_already(self):
        result = slugify("already-a-slug")
        assert result == "already-a-slug"

    def test_special_symbols_removed(self):
        result = slugify("100% pure @wesome!")
        assert "%" not in result
        assert "@" not in result
        assert "!" not in result

    def test_long_input_without_truncate(self):
        text = " ".join(["word"] * 50)
        result = slugify(text)
        assert result == "-".join(["word"] * 50)

    def test_single_character_input(self):
        assert slugify("a") == "a"

    def test_single_punctuation_character_returns_none(self):
        assert slugify(".") is None

    def test_non_ascii_punctuation(self):
        # Chinese comma and other punctuation should be stripped or replaced
        result = slugify("你好，")
        assert result == "ni-hao"