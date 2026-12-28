import json
from pathlib import Path
import pytest
from implementation import slugify


@pytest.fixture
def setup_transliteration_data(tmp_path):
    # Create a temporary slugify_data.json with test transliterations
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u",
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return str(tmp_path)


class TestSlugifyBasic:
    def test_empty_string_returns_none(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("") is None

    def test_punctuation_only_returns_none(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("!@#$%") is None

    def test_basic_ascii_conversion(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("Hello, World!") == "hello-world"

    def test_custom_separator(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_chars(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("é") == "e"

    def test_multiple_unicode_chars(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignored_chars(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("ü", ignore=["ü"]) == "ü"


class TestSlugifyEdgeCases:
    def test_leading_trailing_spaces(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("foo---bar") == "foo-bar"

    def test_truncate_too_small(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("hello world", truncate=1) is None

    def test_ignore_list(self, setup_transliteration_data, monkeypatch):
        monkeypatch.chdir(setup_transliteration_data)
        assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"


class TestSlugifyErrors:
    def test_missing_transliteration_file(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        with pytest.raises(FileNotFoundError):
            slugify("test")