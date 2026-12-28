# test_slugify.py

import os
import json
import pytest
from implementation import slugify

@pytest.fixture(autouse=True)
def slugify_data_json(tmp_path, monkeypatch):
    """
    Creates a slugify_data.json file in the test directory and monkeypatches __file__.
    """
    # Example transliteration map for tests
    translit_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "19990": "Shi ",
        "30028": "Jie ",
        "233": "e",
        "252": "u",
        "25243": "Test ",
        "8212": "-",  # em dash
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(translit_map, f)
    # Monkeypatch __file__ to simulate implementation.py in tmp_path
    monkeypatch.setattr("implementation.__file__", str(tmp_path / "implementation.py"))
    yield

class TestSlugifyBasic:
    def test_ascii_simple(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_ascii_with_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_ascii_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_string_returns_none(self):
        assert slugify("") is None

    def test_punctuation_only_returns_none(self):
        assert slugify("!!!") is None

    def test_only_spaces_returns_none(self):
        assert slugify("     ") is None

    def test_separator_multiple_characters(self):
        assert slugify("foo bar baz", separator="__") == "foo__bar__baz"

    def test_separator_strip(self):
        assert slugify("  foo  ", separator="_") == "foo"

class TestSlugifyTransliteration:
    def test_unicode_transliteration(self):
        # 你好 = 20320, 22909; translit: "Ni ", "Hao "
        assert slugify("你好") == "ni-hao"

    def test_unicode_transliteration_with_ascii(self):
        # "你好, world!" => "ni-hao-world"
        assert slugify("你好, world!") == "ni-hao-world"

    def test_unicode_with_punctuation(self):
        # "你好，世界" (20320,22909,65292,19990,30028)
        # 65292 is '，' (Chinese comma), not in translit_map, so removed
        # 19990: "Shi ", 30028: "Jie "
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignore(self):
        # ignore ["你", "好"]
        # "你好，世界" => "你好-shi-jie"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_with_ignore_str(self):
        # ignore "你"
        # "你好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_unicode_with_partial_transliteration(self):
        # "é" (233) => "e"
        assert slugify("Café") == "cafe"

    def test_unicode_with_multiple_ignored(self):
        # ignore ["你", "好", "世"]
        # "你好，世界" => "你好-jie"
        assert slugify("你好，世界", ignore=["你", "好", "世"]) == "你好-jie"

class TestSlugifyTruncate:
    def test_truncate_exact(self):
        # "call-me-maybe" truncated to 10: "call-me"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_short(self):
        # "call-me-maybe" truncated to 5: "call"
        assert slugify("Call me maybe", truncate=5) == "call"

    def test_truncate_too_small(self):
        # "call-me-maybe" truncated to 1: None (no word fits)
        assert slugify("Call me maybe", truncate=1) is None

    def test_truncate_to_separator(self):
        # "foo-bar-baz" truncated to 7: "foo-bar"
        assert slugify("foo bar baz", truncate=7) == "foo-bar"

    def test_truncate_with_custom_separator(self):
        # "foo__bar__baz" truncated to 8: "foo__bar"
        assert slugify("foo bar baz", separator="__", truncate=8) == "foo__bar"

    def test_truncate_with_ignored_chars(self):
        # "你好-shi-jie" truncated to 4: "你好"
        assert slugify("你好，世界", ignore=["你", "好"], truncate=4) == "你好"

    def test_truncate_with_no_separator(self):
        # "madamimadam" truncated to 5: "madam"
        assert slugify("Madam, I'm Adam", separator="", truncate=5) == "madam"

class TestSlugifyIgnore:
    def test_ignore_punctuation(self):
        # ignore "," in "foo,bar" => "foo,bar"
        assert slugify("foo,bar", ignore=",") == "foo,bar"

    def test_ignore_multiple_punctuation(self):
        # ignore [",", "!"] in "foo,bar!baz" => "foo,bar!baz"
        assert slugify("foo,bar!baz", ignore=[",", "!"]) == "foo,bar!baz"

    def test_ignore_unicode_char(self):
        # ignore "é" in "Café" => "café"
        assert slugify("Café", ignore="é") == "café"

    def test_ignore_and_transliterate_mix(self):
        # ignore "你", transliterate "好" => "你-hao"
        assert slugify("你好", ignore="你") == "你-hao"

    def test_ignore_separator_char(self):
        # ignore "-" in "foo-bar" => "foo-bar"
        assert slugify("foo-bar", ignore="-") == "foo-bar"

    def test_ignore_separator_and_custom_separator(self):
        # ignore "_" in "foo_bar_baz", separator="_" => "foo_bar_baz"
        assert slugify("foo_bar_baz", separator="_", ignore="_") == "foo_bar_baz"

class TestSlugifyEdgeCases:
    def test_all_ignored(self):
        # All input is ignored, should return the input
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_and_truncate(self):
        # All input is ignored, but truncate cuts it to None
        assert slugify("!!!", ignore="!", truncate=0) is None

    def test_separator_in_ignore_and_truncate(self):
        # ignore "-" and truncate
        assert slugify("foo-bar-baz", ignore="-", truncate=5) == "foo-"

    def test_unicode_em_dash_transliteration(self):
        # em dash (8212) mapped to "-" in translit_map
        assert slugify("foo—bar") == "foo-bar"

    def test_unicode_em_dash_ignored(self):
        # em dash (—) ignored
        assert slugify("foo—bar", ignore="—") == "foo—bar"

    def test_truncate_removes_all(self):
        # "foo-bar" truncated to 1: None
        assert slugify("foo bar", truncate=1) is None

    def test_truncate_removes_all_with_separator(self):
        # "foo__bar" truncated to 2: None
        assert slugify("foo bar", separator="__", truncate=2) is None

    def test_truncate_removes_all_with_ignored(self):
        # "!!!" with ignore "!" and truncate 1: "!"
        assert slugify("!!!", ignore="!", truncate=1) == "!"

class TestSlugifyInputValidation:
    def test_utf8_input(self):
        # Should handle valid UTF-8 input
        assert slugify("Café 你好") == "cafe-ni-hao"

    def test_non_ascii_with_no_transliteration(self, monkeypatch, tmp_path):
        # Remove slugify_data.json to simulate no transliteration
        monkeypatch.setattr("implementation.__file__", str(tmp_path / "implementation.py"))
        # No transliteration: "你好" remains as is, but not alphanumeric, so removed
        assert slugify("你好") is None

    def test_ignore_list_type(self):
        # ignore as list of one char
        assert slugify("foo,bar", ignore=[","]) == "foo,bar"

    def test_ignore_empty_list(self):
        # ignore as empty list, should behave as normal
        assert slugify("foo, bar") == "foo-bar"