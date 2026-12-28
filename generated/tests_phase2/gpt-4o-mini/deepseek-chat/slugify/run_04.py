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
    return json_file

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_case_preservation(self, transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncation(self, transliteration_data):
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
        assert slugify("你好, World!") == "ni-hao-world"
    
    def test_truncate_with_no_valid_words(self, transliteration_data):
        assert slugify("!!!", truncate=1) is None
    
    def test_truncate_with_small_value(self, transliteration_data):
        assert slugify("Hello World", truncate=1) == "h"
    
    def test_ignore_multiple_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好", "，"]) == "你好-shi-jie"
    
    def test_ignore_non_ascii(self, transliteration_data):
        assert slugify("Hello, 世界!", ignore=["世"]) == "hello-shi-jie"