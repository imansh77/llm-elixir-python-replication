import json
import os
import pytest


@pytest.fixture(scope="session", autouse=True)
def slugify_data_file(tmp_path_factory=None):
    """Ensure slugify_data.json exists in the working directory for tests."""
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "228": "a",
        "233": "e",
        "231": "c",
        "20013": "Zhong ",
        "22269": "Guo ",
        "19990": "Shi ",
        "30028": "Jie "
    }
    filename = "slugify_data.json"
    file_existed = os.path.exists(filename)
    original_content = None

    if file_existed:
        with open(filename, "r", encoding="utf-8") as f:
            original_content = f.read()

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f)

    yield

    if file_existed and original_content is not None:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(original_content)
    elif os.path.exists(filename):
        os.remove(filename)


from implementation import slugify


class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false_preserves_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_multiple_spaces_collapsed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_leading_trailing_whitespace(self):
        assert slugify("   hello world   ") == "hello-world"

    def test_simple_words(self):
        assert slugify("simple test") == "simple-test"


class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_custom_separator_multi_char(self):
        assert slugify("hello world", separator="--") == "hello--world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_separator_with_multiple_words(self):
        assert slugify("one two three", separator="_") == "one_two_three"


class TestSlugifyTruncate:
    def test_truncate_basic(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_very_small_value(self):
        result = slugify("hello world", truncate=1)
        assert result is None or len(result) <= 1

    def test_truncate_zero(self):
        result = slugify("hello world", truncate=0)
        assert result is None

    def test_truncate_none_no_truncation(self):
        result = slugify("a very long sentence with many words here")
        assert result == "a-very-long-sentence-with-many-words-here"

    def test_truncate_larger_than_string(self):
        result = slugify("short text", truncate=1000)
        assert result == "short-text"

    def test_truncate_partial_word_excluded(self):
        # "call-me-maybe" full slug; truncate=10 should not include partial "may"
        result = slugify("call me maybe", truncate=10)
        assert "may" not in result or result == "call-me"


class TestSlugifyIgnore:
    def test_ignore_single_char_string(self):
        result = slugify("hello-world", ignore="-")
        assert result == "hello-world"

    def test_ignore_list_of_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_preserves_punctuation(self):
        result = slugify("hello!world", ignore=["!"])
        assert "!" in result

    def test_ignore_empty_list(self):
        result = slugify("hello world", ignore=[])
        assert result == "hello-world"

    def test_ignore_none_default(self):
        result = slugify("hello world")
        assert result == "hello-world"


class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_single_character(self):
        result = slugify("a")
        assert result == "a"

    def test_numbers_only(self):
        result = slugify("12345")
        assert result == "12345"

    def test_alphanumeric_mixed(self):
        result = slugify("abc123")
        assert result == "abc123"

    def test_special_characters_removed(self):
        result = slugify("hello@world#test")
        assert result == "helloworldtest"

    def test_underscore_preserved_by_regex(self):
        # \w in regex includes underscore
        result = slugify("hello_world")
        assert "hello" in result and "world" in result


class TestSlugifyUnicode:
    def test_chinese_transliteration(self):
        result = slugify("你好")
        assert result == "ni-hao"

    def test_accented_characters(self):
        result = slugify("café")
        assert result is not None
        assert "caf" in result

    def test_mixed_language_input(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_unicode_with_ignore(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert "你好" in result


class TestSlugifyCombinations:
    def test_lowercase_with_separator(self):
        result = slugify("Hello World", separator="_", lowercase=True)
        assert result == "hello_world"

    def test_truncate_with_custom_separator(self):
        result = slugify("one two three four", separator="_", truncate=11)
        assert result is not None
        assert "_" in result or result.isalnum()

    def test_uppercase_preserved_with_truncate(self):
        result = slugify("Hello World Test", lowercase=False, truncate=11)
        assert result == "Hello-World"

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello-World", ignore="-", lowercase=False)
        assert result == "Hello-World"

    def test_all_options_combined(self):
        result = slugify(
            "Hello, World! Testing",
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert " " not in result
        assert "," not in result
        assert "!" not in result


class TestSlugifyReturnType:
    def test_returns_string_for_valid_input(self):
        result = slugify("valid input")
        assert isinstance(result, str)

    def test_returns_none_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None

    def test_return_type_none_explicit(self):
        result = slugify("...")
        assert result is None


class TestSlugifyWhitespaceHandling:
    def test_tabs_and_newlines(self):
        result = slugify("hello\tworld\n")
        assert result == "hello-world"

    def test_multiple_consecutive_separators_collapsed(self):
        result = slugify("hello     world")
        assert result == "hello-world"

    def test_only_internal_whitespace(self):
        result = slugify("a b c")
        assert result == "a-b-c"


class TestSlugifyPunctuationRemoval:
    def test_commas_removed(self):
        result = slugify("one, two, three")
        assert result == "one-two-three"

    def test_exclamation_removed(self):
        result = slugify("wow!")
        assert result == "wow"

    def test_question_mark_removed(self):
        result = slugify("really?")
        assert result == "really"

    def test_parentheses_removed(self):
        result = slugify("(hello) (world)")
        assert result == "hello-world"

    def test_ampersand_removed(self):
        result = slugify("cats & dogs")
        assert result == "cats-dogs"


class TestSlugifyCasing:
    def test_lowercase_default_true(self):
        result = slugify("MixedCase")
        assert result == "mixedcase"

    def test_lowercase_explicit_true(self):
        result = slugify("MixedCase", lowercase=True)
        assert result == "mixedcase"

    def test_lowercase_false_all_upper(self):
        result = slugify("ALLCAPS", lowercase=False)
        assert result == "ALLCAPS"

    def test_lowercase_false_all_lower(self):
        result = slugify("alllower", lowercase=False)
        assert result == "alllower"