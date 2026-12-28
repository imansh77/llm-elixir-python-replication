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
def setup_transliteration_data(monkeypatch, transliteration_data):
    monkeypatch.setattr(os.path, 'join', lambda *args: args[-1])
    monkeypatch.setattr(os.path, 'dirname', lambda _: '')
    monkeypatch.setattr(os.path, 'abspath', lambda _: '')
    monkeypatch.setattr('implementation._load_transliteration_data', lambda: json.load(open(transliteration_data)))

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
        assert slugify("你好") == "ni-hao"
    
    def test_ignore_multiple_characters(self):
        assert slugify("Hello, 世界!", ignore=["!", "世"]) == "hello-世界"
    
    def test_truncate_with_no_valid_words(self):
        assert slugify("!!!", truncate=5) is None
    
    def test_truncate_very_small_value(self):
        assert slugify("Hello World", truncate=1) is None
    
    def test_ignore_non_ascii(self):
        assert slugify("Café", ignore=["é"]) == "café"
    
    def test_slug_with_numbers(self):
        assert slugify("Test 123!") == "test-123"
    
    def test_slug_with_special_characters(self):
        assert slugify("Special @#$%^&*() Characters!") == "special-characters"