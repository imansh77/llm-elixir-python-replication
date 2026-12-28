import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(monkeypatch):
    # Mock the transliteration map for testing
    mock_data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    monkeypatch.setattr('implementation._TRANSLITERATION_MAP', mock_data)

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator='') == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_truncation(self, transliteration_data):
        assert slugify("This is a long slug that should be truncated", truncate=10) == "this-is-a"
        assert slugify("Short", truncate=10) == "short"
        assert slugify("A B C D E F G H I J K L M N O P Q R S T U V W X Y Z", truncate=5) == "a-b-c-d-e"
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   foo   bar  ") == "foo-bar"
    
    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_negative_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好，世界") == "ni-hao-shi-jie"
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你"
    
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"