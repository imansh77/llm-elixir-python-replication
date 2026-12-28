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
    os.environ['PWD'] = str(tmp_path)  # Set current working directory for the test
    return data_file

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_unicode_slugification(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_empty_input(self):
        assert slugify("") is None
    
    def test_punctuation_only_input(self):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_repeated_whitespace(self):
        assert slugify("foo    bar") == "foo-bar"
    
    def test_ignore_characters(self):
        assert slugify("Hello, World!", ignore=["W"]) == "hello-World"
    
    def test_truncate(self):
        assert slugify("This is a test string", truncate=10) == "this-is-a"
        assert slugify("This is a test string", truncate=5) == "this"
    
    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_invalid_separator_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", separator=123)
    
    def test_invalid_truncate_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", truncate="10")
    
    def test_negative_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)
    
    def test_ignore_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)
    
    def test_ignore_invalid_list_item(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=["Hello", 123])