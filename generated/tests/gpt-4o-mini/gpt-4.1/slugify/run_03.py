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
        assert slugify("Hello, World!", ignore=",!") == "hello-world"
    
    def test_truncation(self):
        assert slugify("This is a long slug that should be truncated", truncate=20) == "this-is-a-long"
        assert slugify("Short", truncate=10) == "short"
        assert slugify("A B C D E F G H I J K L M N O P Q R S T U V W X Y Z", truncate=5) == "a-b-c-d-e"
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   Hello   World   ") == "hello-world"
        assert slugify("  foo   bar  ", separator="_") == "foo_bar"
    
    def test_mixed_language_input(self):
        assert slugify("你好 Hello") == "ni-hao-hello"
        assert slugify("Hello 你好", lowercase=False) == "Hello-ni-hao"
    
    def test_invalid_input(self):
        with pytest.raises(TypeError):
            slugify(123)  # Non-string input
        with pytest.raises(TypeError):
            slugify(None)  # None input
    
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"
    
    def test_lowercase_option(self):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"
    
    def test_truncate_with_no_valid_slug(self):
        assert slugify("!!!", truncate=5) is None
        assert slugify("   ", truncate=5) is None