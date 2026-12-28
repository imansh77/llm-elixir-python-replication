import json
import pytest
from pathlib import Path

from implementation import slugify


@pytest.fixture(autouse=True)
def slugify_data_file(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file with sample transliteration data
    in a temporary directory and changes the working directory to it,
    so the implementation can find it via a relative path.
    """
    data = {
        "233": "e",       # é
        "20320": "Ni ",    # 你
        "22909": "Hao ",   # 好
        "20013": "Zhong ", # 中 (not used but included for completeness)
        "22269": "Guo ",   # 国
        "22515": "shi",    # placeholder, not a real mapping used explicitly
        "19990": "Shi ",   # 世
        "22827": "Jie ",   # 夫 (not exact, placeholder)
        "30028": "Jie ",   # 界
    }
    data_file = tmp_path / "slugify_data.json"
    data_file.write_text(json.dumps(data), encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    yield data_file


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed_with_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate_without_breaking_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_default_lowercase_true(self):
        assert slugify("HELLO") == "hello"

    def test_default_separator_is_hyphen(self):
        assert slugify("foo bar") == "foo-bar"


class TestSlugifyWhitespace:
    def test_leading_and_trailing_whitespace_removed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_multiple_internal_spaces_collapsed(self):
        assert slugify("foo     bar") == "foo-bar"

    def test_tabs_and_newlines_treated_as_whitespace(self):
        assert slugify("foo\tbar\nbaz") == "foo-bar-baz"

    def test_only_whitespace_returns_none(self):
        assert slugify("   ") is None


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_none_like_falsy_input_returns_none(self):
        # Empty string is the only falsy str; ensure behavior for it.
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_single_punctuation_character_returns_none(self):
        assert slugify(".") is None

    def test_mixed_punctuation_and_whitespace_returns_none(self):
        assert slugify(" ,, . ! ") is None


class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_multichar(self):
        assert slugify("Hello World", separator="--") == "hello--world"

    def test_empty_separator_concatenates_words(self):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_with_special_regex_chars(self):
        result = slugify("foo bar", separator=".")
        assert result == "foo.bar"


class TestSlugifyLowercase:
    def test_lowercase_default_applies(self):
        assert slugify("ABC DEF") == "abc-def"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("ABC DEF", lowercase=False) == "ABC-DEF"

    def test_lowercase_false_mixed_case_preserved(self):
        assert slugify("HeLLo WoRLD", lowercase=False) == "HeLLo-WoRLD"


class TestSlugifyTruncate:
    def test_truncate_exact_fit(self):
        # "call" is length 4; ensure exact-length truncation works.
        result = slugify("call me maybe", truncate=4)
        assert result == "call"

    def test_truncate_very_small_value_may_return_none(self):
        # With truncate=1, "call" (len 4) doesn't fit; no words fit => None
        result = slugify("call me maybe", truncate=1)
        assert result is None

    def test_truncate_value_two(self):
        # "me" has length 2, might fit depending on algorithm;
        # but "call" won't fit first, so likely None unless "me" alone fits.
        result = slugify("call me maybe", truncate=2)
        assert result is None or result == "me"

    def test_truncate_larger_than_string_returns_full_slug(self):
        result = slugify("call me maybe", truncate=100)
        assert result == "call-me-maybe"

    def test_truncate_none_default_no_truncation(self):
        result = slugify("a very long sentence used for testing truncation behavior")
        assert result == "a-very-long-sentence-used-for-testing-truncation-behavior"

    def test_truncate_with_custom_separator(self):
        result = slugify("call me maybe", truncate=10, separator="_")
        assert result == "call_me"


class TestSlugifyIgnore:
    def test_ignore_string_preserves_characters(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_list_preserves_multiple_chars(self):
        result = slugify("a#b#c", ignore=["#"])
        assert result == "a#b#c"

    def test_ignore_as_string_type(self):
        result = slugify("a#b#c", ignore="#")
        assert result == "a#b#c"

    def test_ignore_none_default_behavior(self):
        result = slugify("a#b#c", ignore=None)
        assert result == "a-b-c"

    def test_ignore_empty_list(self):
        result = slugify("a#b#c", ignore=[])
        assert result == "a-b-c"

    def test_ignore_characters_not_present_in_string(self):
        result = slugify("hello world", ignore=["@", "#"])
        assert result == "hello-world"


class TestSlugifyUnicode:
    def test_accented_character_transliterated(self):
        # é -> e based on sample transliteration map
        result = slugify("café")
        assert result == "cafe"

    def test_chinese_characters_transliterated(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_chinese_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你好" in result

    def test_mixed_ascii_and_unicode(self):
        result = slugify("hello 你好 world")
        assert result == "hello-ni-hao-world"

    def test_unicode_normalization_applied(self):
        # Using a precomposed vs decomposed form of é should yield same slug
        precomposed = "café"  # é as single codepoint
        decomposed = "cafe\u0301"  # e + combining acute accent
        result_precomposed = slugify(precomposed)
        result_decomposed = slugify(decomposed)
        assert result_precomposed == result_decomposed == "cafe"


class TestSlugifyPunctuationHandling:
    def test_multiple_punctuation_collapsed_to_single_separator(self):
        assert slugify("hello!!!world") == "hello-world"

    def test_punctuation_between_words_replaced(self):
        assert slugify("hello, world! how are you?") == "hello-world-how-are-you"

    def test_hyphens_in_input_preserved_as_separator(self):
        result = slugify("well-known-fact")
        assert result == "well-known-fact"

    def test_underscore_treated_as_punctuation(self):
        result = slugify("foo_bar")
        assert result == "foo-bar"


class TestSlugifyAlphanumeric:
    def test_numbers_preserved(self):
        assert slugify("Top 10 Movies") == "top-10-movies"

    def test_alphanumeric_mixed(self):
        assert slugify("abc123def456") == "abc123def456"

    def test_only_numbers(self):
        assert slugify("12345") == "12345"


class TestSlugifyReturnType:
    def test_return_type_is_str_on_success(self):
        result = slugify("hello world")
        assert isinstance(result, str)

    def test_return_type_is_none_on_failure(self):
        result = slugify("!!!")
        assert result is None


class TestSlugifyMissingDataFile:
    def test_missing_data_file_falls_back_gracefully(self, tmp_path, monkeypatch):
        # Change to a directory with no slugify_data.json
        empty_dir = tmp_path / "empty"
        empty_dir.mkdir()
        monkeypatch.chdir(empty_dir)

        result = slugify("Hello World")
        assert result == "hello-world"

    def test_missing_data_file_unicode_falls_back_to_space(self, tmp_path, monkeypatch):
        empty_dir = tmp_path / "empty2"
        empty_dir.mkdir()
        monkeypatch.chdir(empty_dir)

        # Without transliteration data, unicode chars become separators
        result = slugify("你好 world")
        assert result == "world"


class TestSlugifyCombinedOptions:
    def test_combined_separator_lowercase_truncate(self):
        result = slugify(
            "The Quick Brown Fox",
            separator="_",
            lowercase=True,
            truncate=15,
        )
        assert result == "the_quick_brown"

    def test_combined_ignore_and_lowercase_false(self):
        result = slugify("Foo#Bar", ignore=["#"], lowercase=False)
        assert result == "Foo#Bar"

    def test_combined_all_options(self):
        result = slugify(
            "Héllo, Wörld!",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "_" in result or result.isalnum()


class TestSlugifyConsecutiveSeparators:
    def test_consecutive_separators_from_input_collapsed(self):
        result = slugify("foo---bar")
        assert result == "foo-bar"

    def test_consecutive_spaces_and_punctuation_mixed(self):
        result = slugify("foo -- ,, bar")
        assert result == "foo-bar"