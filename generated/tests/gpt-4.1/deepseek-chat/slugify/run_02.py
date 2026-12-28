# test_slugify.py

import json
import pytest
import unicodedata
from pathlib import Path
from unittest import mock

from implementation import slugify

@pytest.fixture(autouse=True)
def transliteration_map(tmp_path, monkeypatch):
    """
    Fixture to create a temporary slugify_data.json and patch the implementation's transliteration map.
    """
    # Example transliteration data for tests
    translit_data = {
        "20320": "Ni",    # 你
        "22909": "Hao",   # 好
        "19990": "Shi",   # 世
        "30028": "Jie",   # 界
        "233": "e",       # é
        "252": "u",       # ü
        "246": "o",       # ö
        "25240": "de",    # 的
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_data, f)
    # Patch Path("slugify_data.json") to point to our temp file
    with mock.patch("implementation.Path") as MockPath:
        MockPath.return_value.exists.return_value = True
        MockPath.return_value.__truediv__.side_effect = lambda x: data_path
        MockPath.return_value.open = data_path.open
        MockPath.return_value.__str__.return_value = str(data_path)
        # Patch open to use our file
        with mock.patch("implementation.open", create=True) as mock_open:
            mock_open.side_effect = open
            # Patch the transliteration map in the implementation
            with mock.patch.dict("implementation._TRANSLITERATION_MAP", translit_data, clear=True):
                yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_exact(self):
        assert slugify("Call me maybe", truncate=12) == "call-me-mayb"

    def test_ascii_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) == "ca"

    def test_ascii_truncate_separator_end(self):
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_ascii_empty(self):
        assert slugify("") is None

    def test_ascii_only_punctuation(self):
        assert slugify("!!!") is None

    def test_ascii_whitespace_only(self):
        assert slugify("    ") is None

    def test_ascii_leading_trailing_whitespace(self):
        assert slugify("   foo   bar  ") == "foo-bar"

    def test_ascii_repeated_whitespace(self):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_custom_separator(self):
        assert slugify("foo bar baz", separator="_") == "foo_bar_baz"

    def test_ascii_separator_multiple_chars(self):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_ascii_separator_truncate(self):
        assert slugify("foo bar baz", separator="--", truncate=8) == "foo--bar"

    def test_ascii_separator_truncate_ends_with_separator(self):
        assert slugify("foo bar baz", separator="--", truncate=7) == "foo--ba"

    def test_ascii_separator_truncate_removes_trailing_separator(self):
        assert slugify("foo bar baz", separator="--", truncate=9) == "foo--bar"

class TestSlugifyUnicodeTransliteration:
    def test_unicode_transliteration(self):
        # 你好 (Ni Hao) -> ni-hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ignored(self):
        # 你好 (Ni Hao), ignore ["你", "好"] => 你好
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_unicode_transliteration_with_partial_ignore(self):
        # 你好 (Ni Hao), ignore ["你"] => 你-hao
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_unicode_mixed_with_ascii(self):
        # 你好, world! -> ni-hao-world
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # 你好，世界 (Ni Hao, Shi Jie) -> ni-hao-shi-jie
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignored_and_ascii(self):
        # 你好，世界 (Ni Hao, Shi Jie), ignore ["你", "好"] => 你好-shi-jie
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_non_ascii_letters(self):
        # Café -> cafe
        assert slugify("Café") == "cafe"

    def test_unicode_with_umlaut(self):
        # Über -> uber
        assert slugify("Über") == "uber"

    def test_unicode_with_multiple_ignored(self):
        # 你好世界 (Ni Hao Shi Jie), ignore ["你", "界"] => 你-hao-shi-界
        assert slugify("你好世界", ignore=["你", "界"]) == "你-hao-shi-界"

    def test_unicode_with_symbol(self):
        # 你好@世界 (Ni Hao @ Shi Jie) -> ni-hao-shi-jie (symbol removed)
        assert slugify("你好@世界") == "ni-hao-shi-jie"

    def test_unicode_with_symbol_ignored(self):
        # 你好@世界, ignore ["@"] => ni-hao-@-shi-jie
        assert slugify("你好@世界", ignore=["@"]) == "ni-hao-@-shi-jie"

    def test_unicode_with_decomposed_char(self):
        # é (e + ́) should normalize to é and transliterate to e
        s = unicodedata.normalize("NFD", "é")
        assert slugify(s) == "e"

class TestSlugifyIgnoreOption:
    def test_ignore_string(self):
        # ignore as string, not list
        assert slugify("foo@bar", ignore="@") == "foo@bar"

    def test_ignore_multiple_chars(self):
        # ignore as string with multiple chars
        assert slugify("foo@bar#baz", ignore="@#") == "foo@bar#baz"

    def test_ignore_list(self):
        # ignore as list
        assert slugify("foo@bar#baz", ignore=["@", "#"]) == "foo@bar#baz"

    def test_ignore_separator(self):
        # ignore separator char, should not be replaced
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_space(self):
        # ignore space, should not be replaced by separator
        assert slugify("foo bar", ignore=" ") == "foo bar"

    def test_ignore_and_truncate(self):
        # ignore char, but truncation may cut it off
        assert slugify("foo@bar", ignore="@", truncate=5) == "foo@"

    def test_ignore_and_lowercase_false(self):
        assert slugify("FOO@BAR", ignore="@", lowercase=False) == "FOO@BAR"

class TestSlugifyValidationAndEdgeCases:
    def test_no_alphanum_after_cleanup(self):
        # Only ignored chars, but none are alphanum
        assert slugify("@@@", ignore="@") is None

    def test_truncate_too_small_for_any_word(self):
        # Truncate smaller than any word
        assert slugify("foo bar", truncate=1) == "f"

    def test_truncate_zero(self):
        # Truncate=0 should return None
        assert slugify("foo bar", truncate=0) is None

    def test_truncate_negative(self):
        # Truncate<0 should be ignored (no truncation)
        assert slugify("foo bar", truncate=-1) == "foo-bar"

    def test_separator_is_alphanumeric(self):
        # Separator is alphanumeric, allowed
        assert slugify("foo bar", separator="x") == "fooxbar"

    def test_separator_is_ignored_char(self):
        # Separator is in ignore, should not be replaced
        assert slugify("foo bar", separator="-", ignore="-") == "foo-bar"

    def test_separator_is_space(self):
        # Separator is space, should preserve spaces
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_empty(self):
        # Separator is empty string, words are joined
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_input_is_none(self):
        # None input should raise TypeError
        with pytest.raises(TypeError):
            slugify(None)

    def test_input_is_not_str(self):
        # Non-str input should raise TypeError
        with pytest.raises(TypeError):
            slugify(123)

    def test_ignore_is_not_str_or_list(self):
        # Ignore is int, should raise TypeError
        with pytest.raises(TypeError):
            slugify("foo", ignore=1)

class TestSlugifyComplexCases:
    def test_mixed_language_and_punctuation(self):
        # "你好, world! @2024" -> ni-hao-world-2024
        assert slugify("你好, world! @2024") == "ni-hao-world-2024"

    def test_long_text_truncate(self):
        text = "The quick brown fox jumps over the lazy dog"
        assert slugify(text, truncate=15) == "the-quick-brown"

    def test_long_text_truncate_separator(self):
        text = "The quick brown fox jumps"
        # Truncate in the middle of a word, should not break word
        assert slugify(text, truncate=10) == "the-quick"

    def test_long_text_truncate_exact_word(self):
        text = "The quick brown"
        assert slugify(text, truncate=14) == "the-quick-bro"

    def test_long_text_truncate_removes_trailing_separator(self):
        text = "foo bar baz"
        assert slugify(text, truncate=7) == "foo-bar"

    def test_unicode_and_ascii_with_ignore_and_truncate(self):
        # 你好, world! ignore ["你"], truncate=8 -> 你-world
        assert slugify("你好, world!", ignore=["你"], truncate=8) == "你-world"

    def test_unicode_with_de_trailing_separator(self):
        # 你好 世界, separator="--", truncate=7 -> ni--hao
        assert slugify("你好 世界", separator="--", truncate=7) == "ni--hao"