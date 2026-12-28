# test_slugify.py

import pytest
import json
from pathlib import Path
from unittest import mock

from implementation import slugify

@pytest.fixture
def translit_data(tmp_path):
    # Example transliteration data
    data = {
        "20320": "Ni",
        "22909": "Hao",
        "19990": "Shi",
        "30028": "Jie",
        "233": "e",
        "252": "u",
        "246": "o",
        "241": "n",
        "8217": "'",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return data, file_path

@pytest.fixture
def patch_translit_data(monkeypatch, translit_data):
    _, file_path = translit_data
    # Patch __file__ to point to a dummy file in tmp_path
    dummy_file = file_path.parent / "implementation.py"
    dummy_file.write_text("# dummy")
    monkeypatch.setattr("implementation.__file__", str(dummy_file))
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self, patch_translit_data):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self, patch_translit_data):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_ascii_no_separator(self, patch_translit_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_preserve_case(self, patch_translit_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_ascii_truncate(self, patch_translit_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ascii_truncate_too_small(self, patch_translit_data):
        assert slugify("Call me maybe", truncate=2) == "ca"

    def test_ascii_truncate_zero(self, patch_translit_data):
        assert slugify("Call me maybe", truncate=0) is None

    def test_ascii_truncate_exact(self, patch_translit_data):
        assert slugify("foo bar", truncate=7) == "foo-bar"

    def test_ascii_leading_trailing_whitespace(self, patch_translit_data):
        assert slugify("   foo   bar   ") == "foo-bar"

    def test_ascii_repeated_whitespace(self, patch_translit_data):
        assert slugify("foo    bar   baz") == "foo-bar-baz"

    def test_ascii_only_punctuation(self, patch_translit_data):
        assert slugify("!!!") is None

    def test_ascii_empty_string(self, patch_translit_data):
        assert slugify("") is None

    def test_ascii_only_spaces(self, patch_translit_data):
        assert slugify("     ") is None

    def test_ascii_ignore_characters(self, patch_translit_data):
        assert slugify("foo!bar?baz", ignore=["!"]) == "foo!bar-baz"

    def test_ascii_ignore_multiple(self, patch_translit_data):
        assert slugify("foo!bar?baz", ignore=["!", "?"]) == "foo!bar?baz"

    def test_ascii_ignore_and_separator(self, patch_translit_data):
        assert slugify("foo! bar? baz", ignore=["!"], separator="_") == "foo!_bar_baz"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, patch_translit_data):
        # 你好 (20320, 22909) => Ni Hao
        assert slugify("你好") == "ni-hao"

    def test_unicode_mixed_with_ascii(self, patch_translit_data):
        # 你好, world! => ni-hao-world
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_ignore(self, patch_translit_data):
        # 你好，世界 (ignore 你, 好) => 你好-shi-jie
        # 你: 20320, 好: 22909, 世: 19990, 界: 30028
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_partial_ignore(self, patch_translit_data):
        # ignore only "你"
        assert slugify("你好，世界", ignore=["你"]) == "你-hao-shi-jie"

    def test_unicode_with_custom_separator(self, patch_translit_data):
        assert slugify("你好 世界", separator="_") == "ni_hao_shi_jie"

    def test_unicode_with_truncate(self, patch_translit_data):
        # "ni-hao-shi-jie" truncated to 5: "ni-hao"
        assert slugify("你好世界", truncate=5) == "ni-hao"

    def test_unicode_with_truncate_too_small(self, patch_translit_data):
        # "ni-hao-shi-jie" truncated to 1: "n"
        assert slugify("你好世界", truncate=1) == "n"

    def test_unicode_with_non_transliterated(self, patch_translit_data):
        # Add a char not in translit_data (e.g., emoji)
        assert slugify("你好🙂", ignore=["🙂"]) == "ni-hao-🙂"

    def test_unicode_with_accented(self, patch_translit_data):
        # é (233) => e
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_accents(self, patch_translit_data):
        # ü (252) => u, ö (246) => o, ñ (241) => n
        assert slugify("München, España") == "munchen-espana"

    def test_unicode_with_apostrophe_in_ignore(self, patch_translit_data):
        # ’ (8217) in ignore
        assert slugify("L’année", ignore=["’"]) == "l’année"

class TestSlugifyValidation:
    def test_non_string_input_int(self, patch_translit_data):
        with pytest.raises(TypeError):
            slugify(123)

    def test_non_string_input_none(self, patch_translit_data):
        with pytest.raises(TypeError):
            slugify(None)

    def test_ignore_as_string(self, patch_translit_data):
        # ignore as string: "!" means ignore the character "!"
        assert slugify("foo!bar", ignore="!") == "foo!bar"

    def test_ignore_as_list(self, patch_translit_data):
        assert slugify("foo!bar", ignore=["!"]) == "foo!bar"

    def test_separator_multi_char(self, patch_translit_data):
        assert slugify("foo bar baz", separator="--") == "foo--bar--baz"

    def test_separator_is_space(self, patch_translit_data):
        assert slugify("foo bar baz", separator=" ") == "foo bar baz"

    def test_separator_is_empty(self, patch_translit_data):
        assert slugify("foo bar baz", separator="") == "foobarbaz"

    def test_truncate_with_separator_longer_than_one(self, patch_translit_data):
        # "foo--bar--baz", truncate=7: "foo--ba"
        assert slugify("foo bar baz", separator="--", truncate=7) == "foo--ba"

    def test_truncate_with_separator_and_ignore(self, patch_translit_data):
        # "foo!bar!baz", ignore="!", separator="-", truncate=8: "foo!bar"
        assert slugify("foo!bar!baz", ignore="!", truncate=8) == "foo!bar"

class TestSlugifyNoTranslitFile:
    def test_slugify_without_translit_file(self, monkeypatch):
        # Patch __file__ to a location with no slugify_data.json
        import implementation
        dummy_file = Path(__file__).parent / "dummy_implementation.py"
        dummy_file.write_text("# dummy")
        monkeypatch.setattr("implementation.__file__", str(dummy_file))
        # Should still work for ASCII
        assert slugify("Hello, World!") == "hello-world"
        # Unicode not in translit_data: should remain as is or be removed
        assert slugify("你好") == ""
        # Only punctuation: returns None
        assert slugify("!!!") is None