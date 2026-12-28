import pytest
from implementation import slugify

# Fixture for common test data
@pytest.fixture
def transliteration_data(mocker):
    mocker.patch('implementation._TRANSLIT_MAP', {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    })

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_truncation(self):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is"
        assert slugify("This is a test string", truncate=2) is None
    
    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)
    
    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate="not-an-integer")
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify(None)
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好, World!") == "ni-hao-world"
        assert slugify("Hello 你好") == "hello-ni-hao"