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
    
    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   Hello   World   ") == "hello-world"
    
    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("foo   bar   baz", separator="_") == "foo_bar_baz"
    
    def test_non_ascii_input(self):
        assert slugify("Café", ignore=["é"]) == "café"
        assert slugify("München") == "munchen"
    
    def test_case_handling(self):
        assert slugify("Mixed CASE", lowercase=True) == "mixed-case"
        assert slugify("Mixed CASE", lowercase=False) == "Mixed-CASE"
    
    def test_invalid_slug(self):
        assert slugify("!!!", ignore=["!"]) is None
        assert slugify("1234!@#$%^&*()") is None