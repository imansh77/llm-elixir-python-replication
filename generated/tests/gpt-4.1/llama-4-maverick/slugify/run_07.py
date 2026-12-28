# test_slugify.py

import pytest
import json
import builtins
from unittest.mock import patch, mock_open

from implementation import slugify

@pytest.fixture(scope="module")
def transliteration_data():
    # Example transliteration data for testing
    # 20320: 你, 22909: 好, 19990: 世, 30028: 界, 233: é
    return {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",  # ü
        "246": "o",  # ö
        "241": "n",  # ñ
    }

@pytest.fixture(autouse=True)
def patch_transliteration_data(transliteration_data):
    # Patch open() to return our transliteration_data as JSON
    m = mock_open(read_data=json.dumps(transliteration_data))
    with patch("builtins.open", m):
        # Patch the module-level TRANSLITERATION_DATA
        with patch("implementation.TRANSLITERATION_DATA", transliteration_data):
            yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-maybe"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ascii_truncate_one_word(self):
        assert slugify("Call me maybe", truncate=4) == "call"

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self):
        assert slugify("!!!...") is None

    def test_ascii_empty_string(self):
        assert slugify("") is None

    def test_ascii_only_spaces(self):
        assert slugify("     ") is None

    def test_ascii_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao"
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accents(self):
        # "Café déjà vu" => "cafe-deja-vu"
        assert slugify("Café déjà vu") == "cafe-deja-vu"

    def test_unicode_with_umlaut(self):
        # "für ökonomisch" => "fur-okonomisch"
        assert slugify("für ökonomisch") == "fur-okonomisch"

    def test_unicode_with_tilde(self):
        # "niño" => "nino"
        assert slugify("niño") == "nino"

    def test_unicode_with_custom_separator(self):
        # "你好 世界" => "ni_hao_shi_jie"
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_truncate(self):
        # "你好 世界" => "ni-hao-shi-jie", truncate=5 => "ni-hao"
        assert slugify("你好 世界", truncate=5) == "ni-hao"

class TestSlugifyIgnoreOption:
    def test_ignore_single_char(self):
        # Ignore "你", so it is preserved
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_list_of_chars(self):
        # Ignore ["你", "好"], so both are preserved
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_ascii_punctuation(self):
        # Ignore "!", so it is preserved
        assert slugify("Hello, World!", ignore="!") == "hello-world!"

    def test_ignore_unicode_char(self):
        # Ignore "é", so it is preserved
        assert slugify("Café déjà vu", ignore="é") == "cafe-déja-vu"

    def test_ignore_multiple_ascii(self):
        # Ignore "a" and "e"
        assert slugify("Café déjà vu", ignore=["a", "e"]) == "cafe-deja-vu"

    def test_ignore_separator_char(self):
        # Ignore "-", so it is preserved even if used as separator
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_with_truncate(self):
        # Ignore "你", truncate=3, should only fit "你"
        assert slugify("你好", ignore="你", truncate=3) == "你"

    def test_ignore_with_custom_separator(self):
        # Ignore "你", separator="_"
        assert slugify("你好 世界", ignore="你", separator="_") == "你_hao_shi_jie"

class TestSlugifyInputValidation:
    def test_non_string_input_int(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_non_string_input_bytes(self):
        with pytest.raises(TypeError):
            slugify(b"hello")

    def test_non_string_input_none(self):
        with pytest.raises(TypeError):
            slugify(None)

class TestSlugifyEdgeCases:
    def test_truncate_zero(self):
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # Negative truncate is not specified, but should behave as no truncation
        assert slugify("foo bar", truncate=-1) == "foo-bar"

    def test_separator_is_alphanumeric(self):
        # Separator is "x", which is alphanumeric
        assert slugify("foo bar baz", separator="x") == "fooxbarxbaz"

    def test_separator_is_ignored_char(self):
        # Separator is "_", and "_" is also in ignore
        assert slugify("foo bar", separator="_", ignore="_") == "foo_bar"

    def test_ignore_is_empty_list(self):
        assert slugify("foo bar", ignore=[]) == "foo-bar"

    def test_ignore_is_empty_string(self):
        assert slugify("foo bar", ignore="") == "foo-bar"

    def test_ignore_is_none(self):
        assert slugify("foo bar", ignore=None) == "foo-bar"

    def test_separator_is_empty_string(self):
        # All words concatenated
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_separator_is_space(self):
        # Spaces preserved as separator
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_input_with_only_ignored_chars(self):
        # Only ignored chars, should return them as slug
        assert slugify("!!!", ignore="!") == "!"

    def test_input_with_only_ignored_and_spaces(self):
        # Only ignored chars and spaces, should return ignored chars
        assert slugify("! ! !", ignore="!") == "!-!-!"

    def test_input_with_only_ignored_and_punctuation(self):
        # Only ignored chars and punctuation, should return ignored chars
        assert slugify("!@#", ignore="!@#") == "!@#"

class TestSlugifyUnicodeNormalization:
    def test_combining_diacritics(self):
        # "e\u0301" is "e" + combining acute accent, should become "e"
        assert slugify("e\u0301clair") == "eclair"

    def test_mixed_normalization(self):
        # "Café" with precomposed and decomposed forms
        assert slugify("Cafe\u0301 déjà vu") == "cafe-deja-vu"
        assert slugify("Café déjà vu") == "cafe-deja-vu"