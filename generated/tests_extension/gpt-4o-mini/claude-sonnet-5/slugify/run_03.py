import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(mocker):
    mocker.patch('implementation._load_transliteration_data', return_value={
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    })

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_preserve_case(self, transliteration_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncate_slug(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_empty_input(self):
        assert slugify("") is None
    
    def test_punctuation_only_input(self):
        assert slugify("!!!") is None
    
    def test_invalid_type_input(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_ignore_multiple_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好", "，"]) == "你好世界"
    
    def test_truncate_with_no_valid_words(self, transliteration_data):
        assert slugify("!!!", truncate=5) is None
    
    def test_truncate_with_small_value(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
    
    def test_ignore_with_empty_string(self, transliteration_data):
        assert slugify("Hello World", ignore="") == "hello-world"
    
    def test_ignore_with_list(self, transliteration_data):
        assert slugify("Hello World!", ignore=["!"]) == "hello-world!"