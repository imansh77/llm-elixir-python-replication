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
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Madam, I'm Adam", separator="", transliteration_data=transliteration_data) == "madamimadam"
    
    def test_preserve_case(self, transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False, transliteration_data=transliteration_data) == "StUdLy-CaPs"
    
    def test_truncate_slug(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10, transliteration_data=transliteration_data) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"], transliteration_data=transliteration_data) == "你好-shi-jie"
    
    def test_empty_input(self, transliteration_data):
        assert slugify("", transliteration_data=transliteration_data) is None
    
    def test_punctuation_only_input(self, transliteration_data):
        assert slugify("!!!", transliteration_data=transliteration_data) is None
    
    def test_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ", transliteration_data=transliteration_data) == "foo-bar"
    
    def test_multiple_spaces(self, transliteration_data):
        assert slugify("foo    bar", transliteration_data=transliteration_data) == "foo-bar"
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好", transliteration_data=transliteration_data) == "ni-hao"
    
    def test_ignore_with_mixed_language(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"], transliteration_data=transliteration_data) == "你好-shi-jie"
    
    def test_very_small_truncate(self, transliteration_data):
        assert slugify("Hello World", truncate=1, transliteration_data=transliteration_data) is None
        assert slugify("Hello World", truncate=2, transliteration_data=transliteration_data) is None