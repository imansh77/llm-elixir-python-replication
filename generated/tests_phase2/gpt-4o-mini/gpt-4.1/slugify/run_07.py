import pytest
from implementation import slugify

# Fixture for common test data
@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_slugification_with_truncate(self):
        assert slugify("This is a long slug that should be truncated", truncate=20) == "this-is-a-long"
        assert slugify("Short", truncate=3) == "sho"
    
    def test_slugification_with_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_slugification_with_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_slugification_with_special_characters(self):
        assert slugify("Café, crème brûlée!") == "cafe-creme-brulee"
        assert slugify("Hello @ World!") == "hello-world"
    
    def test_slugification_with_non_ascii(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_slugification_with_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)
    
    def test_slugification_with_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate=0)
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)
    
    def test_slugification_with_invalid_ignore(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
        with pytest.raises(TypeError):
            slugify("Test", ignore={})