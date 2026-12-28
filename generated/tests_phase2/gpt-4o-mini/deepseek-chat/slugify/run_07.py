import pytest
import json
from implementation import slugify

@pytest.fixture
def translit_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return json_file

class TestSlugify:
    
    def test_basic_slugification(self, translit_data):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_custom_separator(self, translit_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_case_preservation(self, translit_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncation(self, translit_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, translit_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_empty_input(self, translit_data):
        assert slugify("") is None
    
    def test_punctuation_only_input(self, translit_data):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self, translit_data):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_repeated_whitespace(self, translit_data):
        assert slugify("foo    bar") == "foo-bar"
    
    def test_mixed_language_input(self, translit_data):
        assert slugify("你好") == "ni-hao"
    
    def test_invalid_characters(self, translit_data):
        assert slugify("!!!@#$%^&*()") is None
    
    def test_truncate_with_small_value(self, translit_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) is None
    
    def test_ignore_with_empty_list(self, translit_data):
        assert slugify("Hello, World!", ignore=[]) == "hello-world"
    
    def test_ignore_with_non_ascii(self, translit_data):
        assert slugify("你好，世界", ignore=["你"]) == "ni-shi-jie"
    
    def test_slug_with_only_ignore_characters(self, translit_data):
        assert slugify("你好", ignore=["你", "好"]) is None