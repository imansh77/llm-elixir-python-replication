import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    json_file.write_text(json.dumps(data), encoding='utf-8')
    return str(json_file)

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!", separator="-") == "hello-world"
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_preserve_case(self, transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncate_slug(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_empty_input(self, transliteration_data):
        assert slugify("") is None
    
    def test_punctuation_only_input(self, transliteration_data):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_repeated_whitespace(self, transliteration_data):
        assert slugify("foo    bar") == "foo-bar"
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
    
    def test_ignore_with_mixed_language(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_truncate_with_small_value(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) is None
        assert slugify("Hello World", truncate=3) == "hel"
    
    def test_slug_with_special_characters(self, transliteration_data):
        assert slugify("Café & Restaurant") == "cafe-restaurant"
    
    def test_slug_with_numbers(self, transliteration_data):
        assert slugify("2023 is the year!") == "2023-is-the-year"