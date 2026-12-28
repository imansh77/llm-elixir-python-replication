import pytest
import json
import os
from implementation import slugify

@pytest.fixture
def translit_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    data_file = tmp_path / "slugify_data.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(data_file)

class TestSlugify:
    
    def test_basic_slugification(self, translit_data):
        assert slugify("Hello, World!", translit_data=translit_data) == "hello-world"
    
    def test_slugification_with_custom_separator(self, translit_data):
        assert slugify("Madam, I'm Adam", separator="", translit_data=translit_data) == "madamimadam"
    
    def test_slugification_with_mixed_case(self, translit_data):
        assert slugify("StUdLy CaPs", lowercase=False, translit_data=translit_data) == "StUdLy-CaPs"
    
    def test_slugification_with_truncation(self, translit_data):
        assert slugify("Call me maybe", truncate=10, translit_data=translit_data) == "call-me"
    
    def test_slugification_with_ignore(self, translit_data):
        assert slugify("你好，世界", ignore=["你", "好"], translit_data=translit_data) == "你好-shi-jie"
    
    def test_empty_input(self):
        assert slugify("") is None
    
    def test_punctuation_only_input(self):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_repeated_whitespace(self):
        assert slugify("foo    bar") == "foo-bar"
    
    def test_unicode_transliteration(self, translit_data):
        assert slugify("你好", translit_data=translit_data) == "ni-hao"
    
    def test_ignore_characters(self, translit_data):
        assert slugify("你好，世界", ignore=["你", "好"], translit_data=translit_data) == "你好-shi-jie"
    
    def test_truncate_with_no_valid_slug(self):
        assert slugify("  ", truncate=5) is None
    
    def test_truncate_with_small_value(self):
        assert slugify("Hello World", truncate=1) == "h"
    
    def test_truncate_without_breaking_words(self):
        assert slugify("Hello World", truncate=5) == "hello"