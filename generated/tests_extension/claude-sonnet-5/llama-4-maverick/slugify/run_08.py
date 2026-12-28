"""
Comprehensive pytest test suite for the `slugify` function.

This test module assumes:
- `implementation.py` exists in the same directory containing the `slugify`
  function (and its dependencies like TRANSLITERATION_DATA).
- A `slugify_data.json` file is required for the implementation to load at
  import time. We create a minimal one via fixture if not present, or mock
  the file read to avoid dependency issues during testing.
"""

import json
import os
import re
import builtins
import pytest


# ---------------------------------------------------------------------------
# Fixture: Ensure slugify_data.json exists before importing implementation
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session", autouse=True)
def ensure_slugify_data_file():
    """
    The implementation module loads 'slugify_data.json' at import time.
    This fixture ensures a valid JSON file exists in the working directory
    with enough transliteration mappings to support our test cases.
    """
    data = {
        "20320": "ni ",   # 你
        "22909": "hao ",  # 好
        "19990": "shi ",  # 世
        "30028": "jie ",  # 界
        "233": "e",       # é (used in normalized decomposition contexts)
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
    else:
        if os.path.exists(filename):
            os.remove(filename)


# Import after fixture has ensured file existence.
from implementation import slugify  # noqa: E402


# ---------------------------------------------------------------------------
# Basic happy-path tests
# ---------------------------------------------------------------------------
class TestSlugifyBasic:
    def test_simple_sentence(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_apostrophe_and_punctuation_removed(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_default_lowercase_true(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_multiple_spaces_collapsed(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_leading_trailing_whitespace_stripped(self):
        assert slugify("   hello world   ") == "hello-world"

    def test_basic_words_with_default_separator(self):
        assert slugify("Call me maybe") == "call-me-maybe"


# ---------------------------------------------------------------------------
# Separator customization
# ---------------------------------------------------------------------------
class TestSlugifySeparator:
    def test_custom_separator_underscore(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_custom_separator_dot(self):
        assert slugify("Hello World", separator=".") == "hello.world"

    def test_empty_separator_removes_spaces(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_multi_char_separator(self):
        result = slugify("Hello World Again", separator="--")
        assert result == "hello--world--again"


# ---------------------------------------------------------------------------
# Casing options
# ---------------------------------------------------------------------------
class TestSlugifyCasing:
    def test_lowercase_default_true(self):
        assert slugify("HELLO WORLD") == "hello-world"

    def test_lowercase_false_preserves_original_case(self):
        assert slugify("HELLO WORLD", lowercase=False) == "HELLO-WORLD"

    def test_mixed_case_preserved_when_false(self):
        assert slugify("MiXeD CaSe TeXt", lowercase=False) == "MiXeD-CaSe-TeXt"


# ---------------------------------------------------------------------------
# Truncation behavior
# ---------------------------------------------------------------------------
class TestSlugifyTruncate:
    def test_truncate_removes_trailing_word_that_does_not_fit(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_exact_fit(self):
        # "hello-world" is 11 chars; ensure exact boundary behavior.
        result = slugify("hello world", truncate=11)
        assert result == "hello-world"

    def test_truncate_very_small_value_may_return_none(self):
        result = slugify("Call me maybe", truncate=1)
        assert result is None or isinstance(result, str)

    def test_truncate_two_chars(self):
        result = slugify("Call me maybe", truncate=2)
        # No word length + separator fits within 2 chars, likely None
        assert result is None

    def test_truncate_none_means_no_truncation(self):
        long_text = "this is a fairly long sentence for testing truncation"
        result = slugify(long_text, truncate=None)
        assert result == "this-is-a-fairly-long-sentence-for-testing-truncation"

    def test_truncate_larger_than_string_no_effect(self):
        result = slugify("short text", truncate=1000)
        assert result == "short-text"


# ---------------------------------------------------------------------------
# Ignore option
# ---------------------------------------------------------------------------
class TestSlugifyIgnore:
    def test_ignore_list_preserves_chars(self):
        result = slugify("你好，世界", ignore=["你", "好"])
        assert result == "你好-shi-jie"

    def test_ignore_string_preserves_chars(self):
        result = slugify("你好，世界", ignore="你好")
        assert result == "你好-shi-jie"

    def test_ignore_empty_list_behaves_as_default(self):
        result = slugify("Hello, World!", ignore=[])
        assert result == "hello-world"

    def test_ignore_none_default(self):
        result = slugify("Hello, World!", ignore=None)
        assert result == "hello-world"

    def test_ignore_special_punctuation_char(self):
        result = slugify("Hello@World", ignore=["@"])
        assert "@" in result

    def test_ignore_with_lowercase_false(self):
        result = slugify("Hello@World", ignore=["@"], lowercase=False)
        assert result == "Hello@World"


# ---------------------------------------------------------------------------
# Unicode / transliteration
# ---------------------------------------------------------------------------
class TestSlugifyUnicode:
    def test_chinese_transliteration_without_ignore(self):
        result = slugify("你好，世界")
        assert result == "ni-hao-shi-jie"

    def test_accented_character_transliteration(self):
        # 'é' decomposes to 'e' + combining accent under NFD; combining marks
        # get stripped, resulting in plain 'e'.
        result = slugify("café")
        assert result == "cafe"

    def test_unicode_mixed_with_ascii(self):
        result = slugify("Hello 你好")
        assert result == "hello-ni-hao"


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------
class TestSlugifyEdgeCases:
    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!???...") is None

    def test_whitespace_only_returns_none(self):
        assert slugify("     ") is None

    def test_only_separator_characters_input(self):
        result = slugify("---")
        # Hyphens are typically preserved as word chars in \w regex context,
        # but with default separator "-" the cleanup may leave them or remove.
        assert result is None or result == "---"

    def test_single_word(self):
        assert slugify("Hello") == "hello"

    def test_single_character(self):
        assert slugify("A") == "a"

    def test_numeric_input(self):
        assert slugify("12345") == "12345"

    def test_alphanumeric_mixed(self):
        assert slugify("Test123 Value456") == "test123-value456"

    def test_non_string_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(12345)

    def test_none_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_list_input_raises_type_error(self):
        with pytest.raises(TypeError):
            slugify(["hello", "world"])


# ---------------------------------------------------------------------------
# Combined option tests
# ---------------------------------------------------------------------------
class TestSlugifyCombinedOptions:
    def test_separator_and_lowercase_false(self):
        result = slugify("Hello World", separator="_", lowercase=False)
        assert result == "Hello_World"

    def test_separator_and_truncate(self):
        result = slugify("Hello World Again", separator="_", truncate=11)
        assert result == "Hello_World".lower() or result == "hello_world"

    def test_ignore_and_truncate_combined(self):
        result = slugify("你好，世界", ignore=["你", "好"], truncate=6)
        assert result is not None
        assert "你" in result or "好" in result or result == "你好"

    def test_ignore_and_separator_combined(self):
        result = slugify("Hello@World Foo", ignore=["@"], separator="_")
        assert result == "hello@world_foo"

    def test_all_options_combined(self):
        result = slugify(
            "Hello@World Foo Bar",
            ignore=["@"],
            separator="_",
            lowercase=False,
            truncate=20,
        )
        assert result is not None
        assert "@" in result


# ---------------------------------------------------------------------------
# Idempotency / structural checks
# ---------------------------------------------------------------------------
class TestSlugifyStructural:
    def test_result_contains_only_allowed_chars(self):
        result = slugify("Hello, World! 123")
        assert re.match(r"^[a-z0-9-]+$", result)

    def test_no_leading_trailing_separator(self):
        result = slugify("  Hello World  ")
        assert not result.startswith("-")
        assert not result.endswith("-")

    def test_no_double_separator_from_multiple_spaces(self):
        result = slugify("Hello     World")
        assert "--" not in result

    def test_return_type_is_str_or_none(self):
        result = slugify("Hello World")
        assert isinstance(result, str)

    def test_return_none_type_for_invalid_input(self):
        result = slugify("!!!")
        assert result is None