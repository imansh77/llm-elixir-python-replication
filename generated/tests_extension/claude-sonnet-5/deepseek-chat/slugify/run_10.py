import json
import pytest
from pathlib import Path

from implementation import slugify


@pytest.fixture(scope="session", autouse=True)
def slugify_data_file(tmp_path_factory=None):
    """Ensure slugify_data.json exists alongside the implementation module."""
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "20320": "ni",  # noqa: F601 (test duplication acceptable, last wins)
        "22909": "hao",
        "19990": "shi",
        "23383": "zi",
        "30028": "jie",
    }
    # Build path relative to implementation.py location
    import implementation
    impl_path = Path(implementation.__file__).parent
    data_path = impl_path / "slugify_data.json"

    # Only create if not already present (so we don't clobber a real file)
    created = False
    if not data_path.exists():
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        created = True

    yield data_path

    if created:
        data_path.unlink(missing_ok=True)


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        result = slugify("Madam, I'm Adam", separator="")
        assert result == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO WORLD") == "hello-world"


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

    def test_mixed_alphanumeric(self):
        assert slugify("abc123") == "abc123"


class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_char_separator(self):
        result = slugify("Hello World", separator="--")
        assert result == "hello--world"


class TestSlugifyLowercase:
    def test_lowercase_default_true(self):
        assert slugify("ABC DEF") == "abc-def"

    def test_lowercase_false_preserves_case(self):
        assert slugify("ABC DEF", lowercase=False) == "ABC-DEF"

    def test_lowercase_false_mixed_case(self):
        assert slugify("MixedCASE Text", lowercase=False) == "MixedCASE-Text"


class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        result = slugify("call me", truncate=7)
        assert result == "call-me"

    def test_truncate_cuts_word_out(self):
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("hello world", truncate=1)
        # "hello" doesn't fit in 1 char, so no words fit
        assert result is None

    def test_truncate_value_two(self):
        result = slugify("hello world", truncate=2)
        assert result is None

    def test_truncate_none_means_no_truncation(self):
        result = slugify("a really long sentence here")
        assert result == "a-really-long-sentence-here"

    def test_truncate_larger_than_string(self):
        result = slugify("short", truncate=100)
        assert result == "short"


class TestSlugifyIgnore:
    def test_ignore_string_preserves_chars(self):
        result = slugify("foo@bar", ignore="@")
        assert result == "foo@bar"

    def test_ignore_list_preserves_chars(self):
        result = slugify("foo_bar-baz", ignore=["_"])
        assert "_" in result

    def test_ignore_none_default(self):
        result = slugify("foo@bar")
        assert "@" not in result

    def test_ignore_multiple_chars_in_list(self):
        result = slugify("a#b$c", ignore=["#", "$"])
        assert result == "a#b$c"


class TestSlugifyUnicode:
    def test_accented_character_transliteration(self):
        # é (233) maps to "e" per fixture data
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_characters_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_unicode_normalization_diacritics_removed(self):
        result = slugify("café résumé")
        assert result == "cafe-resume"


class TestSlugifyReturnType:
    def test_returns_string_on_success(self):
        result = slugify("valid input")
        assert isinstance(result, str)

    def test_returns_none_on_failure(self):
        result = slugify("???")
        assert result is None


class TestSlugifyCombinedOptions:
    def test_separator_and_lowercase_false(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_truncate_and_custom_separator(self):
        result = slugify("call me maybe", separator="_", truncate=11)
        assert result == "call_me"

    def test_ignore_and_lowercase_false(self):
        result = slugify("Foo@Bar", ignore="@", lowercase=False)
        assert result == "Foo@Bar"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! 123",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result == "Hello_World_123"


class TestSlugifyPunctuationHandling:
    def test_multiple_punctuation_collapsed(self):
        assert slugify("foo!!!bar") == "foo-bar"

    def test_hyphens_in_input(self):
        assert slugify("well-known-fact") == "well-known-fact"

    def test_underscores_in_input_default(self):
        # underscore is a word character in regex \w, so it may be preserved
        result = slugify("foo_bar")
        assert result is not None

    def test_special_characters_removed(self):
        assert slugify("100% pure") == "100-pure"

    def test_slashes_and_colons(self):
        assert slugify("path/to:file") == "path-to-file"