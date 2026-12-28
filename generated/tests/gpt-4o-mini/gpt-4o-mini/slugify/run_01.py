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
        assert slugify("Madam, I'm Adam", transliteration_data=transliteration_data, separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", transliteration_data=transliteration_data, lowercase=False) == "StUdLy-CaPs"
    
    def test_truncation(self, transliteration_data):
        assert slugify("Call me maybe", transliteration_data=transliteration_data, truncate=10) == "call-me"
        assert slugify("This is a test of truncation", transliteration_data=transliteration_data, truncate=5) == "this"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", transliteration_data=transliteration_data, ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", transliteration_data=transliteration_data, ignore=["!"]) == "hello-world!"
    
    def test_edge_cases(self, transliteration_data):
        assert slugify("", transliteration_data=transliteration_data) is None
        assert slugify("!!!", transliteration_data=transliteration_data) is None
        assert slugify("   ", transliteration_data=transliteration_data) is None
        assert slugify("   foo   bar  ", transliteration_data=transliteration_data) == "foo-bar"
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好", transliteration_data=transliteration_data) == "ni-hao"
        assert slugify("Hello 你好", transliteration_data=transliteration_data) == "hello-ni-hao"
    
    def test_special_characters(self, transliteration_data):
        assert slugify("Café", transliteration_data=transliteration_data) == "cafe"
        assert slugify("Café & Co.", transliteration_data=transliteration_data) == "cafe-co"
    
    def test_multiple_separators(self, transliteration_data):
        assert slugify("foo  bar", transliteration_data=transliteration_data) == "foo-bar"
        assert slugify("foo---bar", transliteration_data=transliteration_data) == "foo-bar"