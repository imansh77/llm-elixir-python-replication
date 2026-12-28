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
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(data_file)

@pytest.fixture(autouse=True)
def setup_transliteration_map(monkeypatch, transliteration_data):
    monkeypatch.setattr('implementation._load_transliteration_map', lambda: json.load(open(transliteration_data)))

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that needs truncation", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_empty_and_punctuation_only_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_leading_trailing_and_repeated_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_invalid_separator(self):
        with pytest.raises(ValueError, match='Separator must be a non-empty string'):
            slugify("Test", separator="")
        with pytest.raises(ValueError, match='Separator must be a non-empty string'):
            slugify("Test", separator=None)

    def test_invalid_truncate_value(self):
        with pytest.raises(ValueError, match='truncate must be a positive integer'):
            slugify("Test", truncate=0)
        with pytest.raises(ValueError, match='truncate must be a positive integer'):
            slugify("Test", truncate=-1)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError, match='ignore must be None, str, or list of str'):
            slugify("Test", ignore=123)

    def test_non_string_input(self):
        with pytest.raises(TypeError, match='Input must be a string'):
            slugify(123)
        with pytest.raises(TypeError, match='Input must be a string'):
            slugify(None)

    def test_mixed_language_input(self):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Hello 你好", ignore=["你", "好"]) == "hello-你好"