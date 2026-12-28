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
    
    def test_empty_and_punctuation_only(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
    
    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"
    
    def test_truncation(self):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is-a"
        assert slugify("This is a test string", truncate=2) is None
    
    def test_mixed_language_input(self):
        assert slugify("你好, World!") == "ni-hao-world"
        assert slugify("Hello 你好", separator="_") == "hello_ni-hao"
    
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"
    
    def test_lowercase_option(self):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"
    
    def test_ignore_multiple_characters(self):
        assert slugify("Hello, 你好, World!", ignore=["你", "好", ","]) == "hello-你好-world"
    
    def test_invalid_slug(self):
        assert slugify("!!!") is None
        assert slugify("1234!@#$") is None