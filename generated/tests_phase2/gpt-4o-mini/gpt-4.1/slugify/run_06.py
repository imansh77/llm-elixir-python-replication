import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_unicode_slugification(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   foo   bar  ") == "foo-bar"
    
    def test_truncate(self):
        assert slugify("This is a long slug", truncate=10) == "this-is-a"
        assert slugify("This is a long slug", truncate=5) is None
        assert slugify("Short slug", truncate=20) == "short-slug"
    
    def test_ignore_characters(self):
        assert slugify("Hello, World!", ignore=",") == "hello-world"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello! How are you?", ignore=["!"]) == "hello-how-are-you"
    
    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)
    
    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate=0)
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)
    
    def test_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
        with pytest.raises(TypeError):
            slugify("Test", ignore={})