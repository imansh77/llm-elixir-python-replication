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
    monkeypatch.setattr(os.path, 'join', lambda *args: args[-1])
    monkeypatch.setattr('implementation._load_transliteration_map', lambda: json.load(open(transliteration_data, 'r', encoding='utf-8')))

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncate_slug(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_empty_input(self):
        assert slugify("") is None
    
    def test_punctuation_only_input(self):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_mixed_language_input(self):
        assert slugify("你好, World!") == "ni-hao-world"
    
    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
    
    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate=0)
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_ignore_as_list(self):
        assert slugify("Hello, 你好!", ignore=["你"]) == "hello-你好"
    
    def test_ignore_as_string(self):
        assert slugify("Hello, 你好!", ignore="你") == "hello-你好"
    
    def test_truncate_with_no_valid_words(self):
        assert slugify("!!!", truncate=5) is None
    
    def test_truncate_with_small_value(self):
        assert slugify("Hello World", truncate=1) is None