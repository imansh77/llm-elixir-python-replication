# test_slugify.py

import os
import json
import pytest
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the same directory as the implementation,
    and ensures the implementation loads it from there.
    """
    # Example transliteration map for test coverage
    translit_map = {
        "20320": "Ni",      # 你
        "22909": "Hao",     # 好
        "19990": "Shi",     # 世
        "30028": "Jie",     # 界
        "233": "e",         # é
        "252": "u",         # ü
        "246": "o",         # ö
        "241": "n",         # ñ
        "8217": "",         # ’ (apostrophe)
    }
    # Find the directory of the implementation.py file
    import implementation
    impl_dir = os.path.dirname(os.path.abspath(implementation.__file__))
    data_path = os.path.join(impl_dir, "slugify_data.json")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    yield
    os.remove(data_path)

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_ascii_with_punctuation(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_only_punctuation(self):
        assert slugify("!!!...,,,") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_separator_empty(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_separator_custom(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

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
        assert slugify("call me maybe", truncate=0) is None

    def test_truncate_negative_raises(self):
        with pytest.raises(ValueError):
            slugify("foo", truncate=-1)

    def test_non_str_input_raises(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_type_error(self):
        with pytest.raises(TypeError):
            slugify("foo", ignore=123)

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # "你好" => "ni-hao" (using translit_map)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ascii(self):
        # "Hello 你好" => "hello-ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_with_punctuation(self):
        # "你好，世界" => "ni-hao-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_accents(self):
        # "Café Münchner" => "cafe-munchner"
        assert slugify("Café Münchner") == "cafe-munchner"

    def test_unicode_with_nonlatin(self):
        # "Señor" => "senor"
        assert slugify("Señor") == "senor"

    def test_unicode_with_umlaut(self):
        # "Schrödinger" => "schrodinger"
        assert slugify("Schrödinger") == "schrodinger"

class TestSlugifyIgnore:
    def test_ignore_single_char_str(self):
        # Ignore "!" so it is preserved
        assert slugify("foo! bar!", ignore="!") == "foo!-bar!"

    def test_ignore_list_of_chars(self):
        # Ignore "!" and "?" so both are preserved
        assert slugify("foo! bar? baz!", ignore=["!", "?"]) == "foo!-bar?-baz!"

    def test_ignore_unicode_chars(self):
        # Ignore "你" and "好" so they are preserved, rest transliterated
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_and_lowercase_false(self):
        # Ignore "A", keep case
        assert slugify("A B C", ignore="A", lowercase=False) == "A-B-C"

    def test_ignore_and_separator(self):
        # Ignore "!" and use "_" as separator
        assert slugify("foo! bar!", ignore="!", separator="_") == "foo!_bar!"

    def test_ignore_and_truncate(self):
        # Ignore "!" and truncate so only first word fits
        assert slugify("foo! bar! baz!", ignore="!", truncate=5) == "foo!"

    def test_ignore_preserves_case_when_lowercase_true(self):
        # Ignore "A", lowercase True, "A" stays uppercase
        assert slugify("A B", ignore="A", lowercase=True) == "A-b"

    def test_ignore_multiple_occurrences(self):
        # Ignore "!" and "?" in multiple places
        assert slugify("!foo? !bar?", ignore=["!", "?"]) == "!foo?-!bar?"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is in ignore, should return the joined ignored chars
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All ignored, but truncate too small
        assert slugify("!!!", ignore="!", truncate=2) is None

    def test_ignore_and_only_punctuation(self):
        # Only punctuation, but some ignored
        assert slugify("!?!", ignore="!") == "!?"

    def test_ignore_and_empty_result(self):
        # All removed, nothing left
        assert slugify("...", ignore="!") is None

    def test_ignore_and_separator_empty(self):
        # Ignore "!" and separator is empty
        assert slugify("foo! bar!", ignore="!", separator="") == "foo!bar!"

    def test_ignore_and_separator_multi(self):
        # Ignore "!" and separator is "--"
        assert slugify("foo! bar!", ignore="!", separator="--") == "foo!--bar!"

    def test_ignore_and_lowercase_preserves(self):
        # Ignore "A", lowercase True, "A" stays uppercase
        assert slugify("A B C", ignore="A", lowercase=True) == "A-b-c"

class TestSlugifyIntegration:
    def test_mixed_language_and_ignore(self):
        # "你好, world!" with ignore "你" => "你-hao-world"
        assert slugify("你好, world!", ignore="你") == "你-hao-world"

    def test_mixed_language_and_truncate(self):
        # "你好，世界 hello" with truncate=8 => "ni-hao"
        assert slugify("你好，世界 hello", truncate=8) == "ni-hao"

    def test_mixed_language_and_separator(self):
        # "你好 世界" with separator="_" => "ni_hao_shi_jie"
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_mixed_language_and_lowercase_false(self):
        # "你好 世界" with lowercase=False => "Ni-Hao-Shi-Jie"
        assert slugify("你好 世界", lowercase=False) == "Ni-Hao-Shi-Jie"

    def test_ignore_and_unicode_and_truncate(self):
        # "你好，世界" with ignore "你", truncate=4 => "你"
        assert slugify("你好，世界", ignore="你", truncate=4) == "你"

    def test_ignore_and_unicode_and_truncate_word_boundary(self):
        # "你好，世界" with ignore "你", truncate=5 => "你-hao"
        assert slugify("你好，世界", ignore="你", truncate=5) == "你-hao"

    def test_ignore_and_unicode_and_truncate_too_small(self):
        # "你好，世界" with ignore "你", truncate=1 => "你"
        assert slugify("你好，世界", ignore="你", truncate=1) == "你"

    def test_ignore_and_unicode_and_truncate_none_fit(self):
        # "你好，世界" with ignore "你", truncate=0 => None
        assert slugify("你好，世界", ignore="你", truncate=0) is None