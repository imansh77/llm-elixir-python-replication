import pytest
import json
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(json_file)

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!", transliteration_data=transliteration_data) == "hello-world"
        assert slugify("Madam, I'm Adam", separator="", transliteration_data=transliteration_data) == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False, transliteration_data=transliteration_data) == "StUdLy-CaPs"
    
    def test_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10, transliteration_data=transliteration_data) == "call-me"
        assert slugify("This is a long slug example", truncate=10, transliteration_data=transliteration_data) == "this-is-a"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"], transliteration_data=transliteration_data) == "你好-shi-jie"
    
    def test_empty_input(self, transliteration_data):
        assert slugify("", transliteration_data=transliteration_data) is None
        assert slugify("!!!", transliteration_data=transliteration_data) is None
    
    def test_whitespace_handling(self, transliteration_data):
        assert slugify("  foo   bar  ", transliteration_data=transliteration_data) == "foo-bar"
        assert slugify("   ", transliteration_data=transliteration_data) is None
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好 Hello", transliteration_data=transliteration_data) == "你好-hello"
    
    def test_special_characters(self, transliteration_data):
        assert slugify("Café & Restaurant", transliteration_data=transliteration_data) == "cafe-restaurant"
        assert slugify("100% Pure", transliteration_data=transliteration_data) == "100-pure"
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_", transliteration_data=transliteration_data) == "hello_world"
        assert slugify("Hello World", separator=" ", transliteration_data=transliteration_data) == "hello world"
    
    def test_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True, transliteration_data=transliteration_data) == "hello-world"
        assert slugify("Hello World", lowercase=False, transliteration_data=transliteration_data) == "Hello-World"