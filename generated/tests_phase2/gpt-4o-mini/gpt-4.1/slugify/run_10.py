import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_truncation(self):
        assert slugify("This is a long slug that should be truncated", truncate=20) == "this-is-a-long"
        assert slugify("Short", truncate=10) == "short"
        assert slugify("A B C D E F G H I J K L M N O P Q R S T U V W X Y Z", truncate=5) == "a-b-c-d-e"
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   Hello   World   ") == "hello-world"
        assert slugify("   Hello   World   ", separator="_") == "hello_world"
    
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
        with pytest.raises(ValueError):
            slugify("Test", truncate="ten")
    
    def test_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
        with pytest.raises(TypeError):
            slugify("Test", ignore={})
    
    def test_mixed_language_input(self):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Hello 你好", ignore=["你", "好"]) == "hello你好"
    
    def test_preserve_case(self):
        assert slugify("Mixed CASE", lowercase=False) == "Mixed-CASE"
        assert slugify("MIXED case", lowercase=True) == "mixed-case"