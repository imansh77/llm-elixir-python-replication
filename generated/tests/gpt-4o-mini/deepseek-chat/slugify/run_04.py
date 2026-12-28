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
    with json_file.open('w', encoding='utf-8') as f:
        json.dump(data, f)
    return json_file

class TestSlugify:
    
    def test_slugify_basic(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_slugify_custom_separator(self, transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_slugify_case_preservation(self, transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_slugify_truncate(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_slugify_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_slugify_empty_input(self, transliteration_data):
        assert slugify("") is None
    
    def test_slugify_punctuation_only(self, transliteration_data):
        assert slugify("!!!") is None
    
    def test_slugify_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_slugify_repeated_whitespace(self, transliteration_data):
        assert slugify("foo    bar") == "foo-bar"
    
    def test_slugify_mixed_language(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
    
    def test_slugify_invalid_characters(self, transliteration_data):
        assert slugify("1234!@#$") == "1234"
    
    def test_slugify_truncate_edge_case(self, transliteration_data):
        assert slugify("This is a test", truncate=2) == "this"
    
    def test_slugify_ignore_with_empty_string(self, transliteration_data):
        assert slugify("!@#$%^&*()", ignore=["!"]) is None