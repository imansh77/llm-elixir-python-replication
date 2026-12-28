"""Comprehensive pytest test suite for the slugify implementation."""

import json
import os
import unicodedata

import pytest

from implementation import slugify, _load_transliteration_data, _transliterate


@pytest.fixture(autouse=True)
def clear_lru_cache():
    """Ensure the transliteration data cache doesn't leak between tests."""
    _load_transliteration_data.cache_clear()
    yield
    _load_transliteration_data.cache_clear()


class TestBasicFunctionality:
    """Tests for basic slugify behavior with standard ASCII input."""

    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_words(self):
        assert slugify("This is a test") == "this-is-a-test"

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_already_slug_like(self):
        assert slugify("already-a-slug") == "already-a-slug"

    def test_numbers_included(self):
        assert slugify("Item 123") == "item-123"

    def test_mixed_alphanumeric(self):
        assert slugify("abc123def456") == "abc123def456"


class TestSeparatorOption:
    """Tests for the separator configuration option."""

    def test_default_separator(self):
        assert slugify("Hello World") == "hello-world"

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_underscore_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_multichar_separator(self):
        assert slugify("Hello World Foo", separator="__") == "hello__world__foo"

    def test_separator_with_special_chars(self):
        # Separator itself doesn't need escaping issues.
        result = slugify("foo bar baz", separator=".")
        assert result == "foo.bar.baz"


class TestLowercaseOption:
    """Tests for the lowercase configuration option."""

    def test_lowercase_default_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true_explicit(self):
        assert slugify("HELLO WORLD", lowercase=True) == "hello-world"

    def test_lowercase_false_with_mixed_input(self):
        result = slugify("Hello, World!", lowercase=False)
        assert result == "Hello-World"


class TestTruncateOption:
    """Tests for the truncate configuration option."""

    def test_truncate_basic(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        # "hello" is 5 chars; should fit exactly.
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_no_words_fit_returns_none(self):
        # A very short truncate value that can't fit any word.
        result = slugify("supercalifragilisticexpialidocious", truncate=1)
        assert result is None

    def test_truncate_none_means_no_truncation(self):
        long_sentence = "this is a fairly long sentence for testing purposes"
        result = slugify(long_sentence, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-for-testing-purposes"

    def test_truncate_large_value_no_effect(self):
        assert slugify("Hello World", truncate=1000) == "hello-world"

    def test_truncate_small_value_2(self):
        # Very small truncate values might eliminate all words.
        result = slugify("Hello World", truncate=2)
        assert result is None or len(result) <= 2

    def test_truncate_allows_single_short_word(self):
        result = slugify("hi there", truncate=2)
        assert result == "hi"

    def test_truncate_accounts_for_separator_length(self):
        # Ensure separator length is included in the length calculation.
        result = slugify("ab cd ef", truncate=5, separator="-")
        # "ab" (2) + "-cd" (3) = 5 total; "ef" would push over.
        assert result == "ab-cd"


class TestIgnoreOption:
    """Tests for the ignore configuration option."""

    def test_ignore_as_list(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_as_string(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_preserves_special_ascii_char(self):
        result = slugify("hello@world", ignore="@")
        assert result == "hello@world"

    def test_ignore_none_default(self):
        result = slugify("hello@world")
        assert result == "hello-world"

    def test_ignore_with_lowercase_false_keeps_ignored_char_case(self):
        # Ignored characters should not be lowercased even if they have case.
        result = slugify("Hello World", ignore="H", lowercase=True)
        assert "H" in result or "h" in result  # sanity, but check exact below
        assert result == "Hello-world"

    def test_ignore_multiple_chars_in_list(self):
        result = slugify("a-b_c", ignore=["-", "_"])
        assert result == "a-b_c"

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_empty_string(self):
        result = slugify("hello world", ignore="")
        assert result == "hello-world"


class TestWhitespaceHandling:
    """Tests for whitespace cleanup behavior."""

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_only_whitespace_input(self):
        assert slugify("   ") is None

    def test_tabs_and_newlines(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_multiple_consecutive_spaces(self):
        assert slugify("foo     bar") == "foo-bar"


class TestEmptyAndInvalidInput:
    """Tests for edge cases involving empty or invalid input."""

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_punctuation_only_various_symbols(self):
        assert slugify("@#$%^&*()") is None

    def test_non_str_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello"])


class TestUnicodeTransliteration:
    """Tests for Unicode transliteration behavior."""

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_character_transliteration(self):
        # é (233) commonly maps to 'e' either via lookup or NFKD fallback.
        result = slugify("café")
        assert result is not None
        assert "caf" in result

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_transliterate_function_uses_lookup(self):
        lookup = {"233": "e"}
        assert _transliterate("é", lookup) == "e"

    def test_transliterate_function_fallback_nfkd(self):
        # Character not in lookup table should fall back to NFKD normalization.
        lookup = {}
        result = _transliterate("é", lookup)
        # NFKD decomposition of é yields 'e' + combining accent, ascii-ignore drops accent.
        assert result == "e"

    def test_transliterate_unmappable_char_returns_empty(self):
        lookup = {}
        result = _transliterate("你", lookup)
        assert result == ""


class TestPunctuationRemoval:
    """Tests ensuring punctuation is properly removed."""

    def test_comma_and_exclamation_removed(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam") == "madam-i-m-adam"

    def test_various_punctuation_removed(self):
        result = slugify("Hello... World??")
        assert result == "hello-world"

    def test_punctuation_between_words_becomes_separator(self):
        result = slugify("foo/bar")
        assert result == "foo-bar"


class TestDataLoading:
    """Tests for the _load_transliteration_data helper function."""

    def test_load_returns_dict(self):
        data = _load_transliteration_data()
        assert isinstance(data, dict)

    def test_load_missing_file_returns_empty_dict(self, monkeypatch, tmp_path):
        # Simulate a missing file by pointing at a directory with no json file.
        _load_transliteration_data.cache_clear()

        original_open = open

        def fake_open(path, *args, **kwargs):
            if "slugify_data.json" in str(path):
                raise FileNotFoundError()
            return original_open(path, *args, **kwargs)

        monkeypatch.setattr("builtins.open", fake_open)
        result = _load_transliteration_data()
        assert result == {}

    def test_load_invalid_json_returns_empty_dict(self, monkeypatch, tmp_path):
        _load_transliteration_data.cache_clear()

        bad_json_content = "{invalid json"

        import io

        def fake_open(path, *args, **kwargs):
            if "slugify_data.json" in str(path):
                return io.StringIO(bad_json_content)
            raise FileNotFoundError()

        monkeypatch.setattr("builtins.open", fake_open)
        result = _load_transliteration_data()
        assert result == {}

    def test_load_uses_cache(self):
        # Calling twice should return the same object reference due to lru_cache.
        result1 = _load_transliteration_data()
        result2 = _load_transliteration_data()
        assert result1 is result2


class TestCombinedOptions:
    """Tests combining multiple options together."""

    def test_lowercase_false_and_custom_separator(self):
        result = slugify("Hello World Foo", lowercase=False, separator="_")
        assert result == "Hello_World_Foo"

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three four", truncate=7, separator="_")
        assert result == "one_two"

    def test_ignore_with_truncate(self):
        result = slugify("你好，世界，测试", ignore=["你", "好"], truncate=8)
        assert result is not None
        assert len(result) <= 8

    def test_ignore_with_lowercase_and_separator(self):
        result = slugify("Hello@World Test", ignore="@", separator="_", lowercase=True)
        assert result == "hello@world_test"

    def test_all_options_combined(self):
        result = slugify(
            "Héllo Wörld Foo Bar",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result


class TestReturnTypeConsistency:
    """Tests to ensure the function's return type is consistent with the spec."""

    def test_valid_input_returns_str(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_invalid_input_returns_none_type(self):
        result = slugify("!!!")
        assert result is None

    def test_only_alphanumerics_and_separator_in_output(self):
        result = slugify("Hello, World! 123 #test")
        assert result is not None
        allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
        assert set(result) <= allowed


class TestSpecificExamplesFromSpec:
    """Direct tests replicating the example calls in the specification."""

    def test_example_hello_world(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_example_madam_im_adam(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_example_studly_caps(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_example_call_me_maybe(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_example_chinese_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_example_whitespace_cleanup(self):
        assert slugify("  foo   bar  ") == "foo-bar"