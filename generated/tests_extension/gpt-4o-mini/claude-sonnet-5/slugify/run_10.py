import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_option(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_truncation(self):
        assert slugify("This is a test of truncation", truncate=10) == "this-is-a"
        assert slugify("This is a test of truncation", truncate=5) is None
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify(None)
    
    def test_lowercase_option(self):
        assert slugify("Hello, World!", lowercase=True) == "hello-world"
        assert slugify("Hello, World!", lowercase=False) == "Hello-World"
    
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"
    
    def test_mixed_language_input(self):
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你好"
        assert slugify("你好 Hello", ignore=["好"]) == "你好-hello"
    
    def test_punctuation_handling(self):
        assert slugify("Madam, I'm Adam!") == "madam-im-adam"
        assert slugify("What's up?") == "whats-up"