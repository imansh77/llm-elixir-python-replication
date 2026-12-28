import pytest
import json
import os
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(file_path)

@pytest.fixture(autouse=True)
def setup_transliteration_map(monkeypatch, transliteration_data):
    monkeypatch.setattr(os.path, 'join', lambda *args: args[-1])
    monkeypatch.setattr('implementation._load_transliteration_map', lambda: json.load(open(transliteration_data, 'r', encoding='utf-8')))

class TestSlugify:
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncation(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_empty_and_invalid_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_slugification_with_non_ascii_characters(self):
        assert slugify("Café", separator="-") == "cafe"
        assert slugify("München", separator="_") == "munchen"

    def test_slugification_with_mixed_languages(self):
        assert slugify("你好, World!") == "ni-hao-world"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_slugification_with_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)

    def test_slugification_with_invalid_ignore(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
        with pytest.raises(TypeError):
            slugify("Test", ignore={})

    def test_slugification_with_very_small_truncate(self):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) == "he"