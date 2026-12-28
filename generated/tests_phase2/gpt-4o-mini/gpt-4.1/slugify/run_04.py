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
        assert slugify("This is a test of truncation", truncate=10) == "this-is-a"
        assert slugify("Short", truncate=3) == "sho"
    
    def test_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)
    
    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_mixed_language_input(self):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Café", ignore=["é"]) == "café"
    
    def test_punctuation_removal(self):
        assert slugify("What's up?") == "whats-up"
        assert slugify("...") is None