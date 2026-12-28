# test_slugify.py

import os
import json
import pytest
import unicodedata
from unittest import mock

from implementation import slugify

@pytest.fixture(scope="module", autouse=True)
def slugify_data_json(tmp_path_factory):
    """
    Creates a slugify_data.json file in the same directory as the implementation,
    with a representative transliteration map for testing.
    """
    # Representative transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "'",        # ’ (right single quotation mark)
    }
    # Find the directory of the implementation.py file
    import implementation
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    # Cleanup after tests
    os.remove(data_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!...") is None

    def test_numbers_and_letters(self):
        assert slugify("abc 123 def") == "abc-123-def"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_separator_empty(self):
        assert slugify("foo bar", separator="") == "foobar"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_lowercase_true(self):
        assert slugify("StUdLy CaPs", lowercase=True) == "studly-caps"

    def test_truncate_exact(self):
        assert slugify("call me maybe", truncate=13) == "call-me-maybe"

    def test_truncate_shorter(self):
        assert slugify("call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("call me maybe", truncate=1) is None

    def test_truncate_zero(self):
        assert slugify("call me maybe", truncate=0) == "call-me-maybe"

    def test_truncate_negative(self):
        assert slugify("call me maybe", truncate=-5) == "call-me-maybe"

    def test_separator_strip(self):
        assert slugify("  foo  ", separator="--") == "foo"

    def test_separator_multi_char(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (should transliterate to ni-hao)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "你好 world" => "ni-hao-world"
        assert slugify("你好 world") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored(self):
        # Ignore "你" and "好", so they remain, rest transliterated
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignored_str(self):
        # Ignore "你" and "好" as a string
        assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"

    def test_unicode_with_non_transliterated(self):
        # "abc Ω" (Omega not in map, should be removed)
        assert slugify("abc Ω") == "abc"

    def test_unicode_with_combining_marks(self):
        # "é" (e + combining acute) should normalize to "e"
        s = "e\u0301"
        assert slugify(s) == "e"

    def test_unicode_with_accented(self):
        # "Café" (é in map as "e")
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # "für" (ü in map as "u")
        assert slugify("für") == "fur"

    def test_unicode_with_tilde(self):
        # "niño" (ñ in map as "n")
        assert slugify("niño") == "nino"

    def test_unicode_with_ignored_punctuation(self):
        # Ignore right single quotation mark (8217)
        s = "rock’n’roll"
        assert slugify(s, ignore=["’"]) == "rock’n’roll"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # Ignore comma
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_list_of_chars(self):
        # Ignore comma and exclamation
        assert slugify("foo, bar!", ignore=[",", "!"]) == "foo,bar!"

    def test_ignore_word(self):
        # Ignore "foo"
        assert slugify("foo bar", ignore=["foo"]) == "foo-bar"

    def test_ignore_mixed(self):
        # Ignore "你" and comma
        assert slugify("你好,世界", ignore=["你", ","]) == "你-hao-shi-jie"

    def test_ignore_separator_char(self):
        # Ignore the separator character itself
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_space(self):
        # Ignore space (should preserve spaces, but slugify still joins with separator)
        assert slugify("foo bar", ignore=" ") == "foo-bar"

class TestSlugifyInputValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_none_input(self):
        with pytest.raises(TypeError):
            slugify(None)

    def test_bytes_input(self):
        with pytest.raises(TypeError):
            slugify(b"foo")

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, should return input as is
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate is too small
        assert slugify("!!!", ignore="!", truncate=1) == "!"

    def test_all_ignored_and_separator(self):
        # All input is ignored, separator should not appear
        assert slugify("!!! !!!", ignore="!") == "!!!-!!!"

    def test_truncate_removes_all(self):
        # Truncate too small for any word
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_removes_some(self):
        # Only first word fits
        assert slugify("foo bar baz", truncate=3) == "foo"

    def test_truncate_with_separator_longer(self):
        # Separator is longer than truncate
        assert slugify("foo bar", separator="----", truncate=2) == "foo"

    def test_truncate_with_separator_exact(self):
        # Separator fits exactly
        assert slugify("foo bar", separator="-", truncate=7) == "foo-bar"

    def test_truncate_with_separator_too_small(self):
        # Truncate smaller than any word
        assert slugify("foo bar", truncate=2) is None

    def test_strip_leading_trailing_separator(self):
        # Input with leading/trailing separator
        assert slugify("-foo-") == "foo"

    def test_strip_leading_trailing_separator_multi(self):
        # Input with multiple leading/trailing separators
        assert slugify("---foo---") == "foo"

class TestSlugifySeparatorBehavior:
    def test_separator_not_alphanumeric(self):
        # Separator is not alphanumeric
        assert slugify("foo bar", separator="*") == "foo*bar"

    def test_separator_unicode(self):
        # Separator is unicode character
        assert slugify("foo bar", separator="✓") == "foo✓bar"

    def test_separator_empty_string(self):
        # No separator, words joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_space(self):
        # Separator is space
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

class TestSlugifyIntegration:
    def test_mixed_language_and_options(self):
        # "你好 Café!" with ignore and custom separator, no lowercase
        assert slugify("你好 Café!", ignore=["你"], separator="_", lowercase=False) == "你_Hao_Cafe"

    def test_long_input_truncate(self):
        s = "The quick brown fox jumps over the lazy dog"
        assert slugify(s, truncate=15) == "the-quick-brown"

    def test_long_input_truncate_exact(self):
        s = "The quick brown fox"
        # "the-quick-brown-fox" is 19 chars
        assert slugify(s, truncate=19) == "the-quick-brown-fox"

    def test_long_input_truncate_partial_word(self):
        s = "The quick brown fox"
        # "the-quick-brown" is 15, "the-quick-brown-fox" is 19
        assert slugify(s, truncate=17) == "the-quick-brown"

    def test_long_input_truncate_separator(self):
        s = "foo bar baz"
        # "foo--bar--baz" is 13, "foo--bar" is 8
        assert slugify(s, separator="--", truncate=8) == "foo--bar"