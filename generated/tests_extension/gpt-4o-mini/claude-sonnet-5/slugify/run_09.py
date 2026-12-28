import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_empty_and_punctuation_only_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_truncation(self):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is-a"

    def test_invalid_types(self):
        with pytest.raises(TypeError):
            slugify(123)  # string must be of type str
        with pytest.raises(TypeError):
            slugify("Test", separator=1)  # separator must be of type str
        with pytest.raises(TypeError):
            slugify("Test", lowercase="yes")  # lowercase must be of type bool
        with pytest.raises(TypeError):
            slugify("Test", truncate="10")  # truncate must be of type int
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)  # ignore must be of type str or list of str
        with pytest.raises(TypeError):
            slugify("Test", ignore=["Test", 1])  # ignore list items must be of type str

    def test_mixed_language_input(self):
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你好"
        assert slugify("你好 Hello", ignore=["你"]) == "你好-hello"

    def test_special_characters(self):
        assert slugify("Café", ignore=["é"]) == "café"
        assert slugify("Café!", separator="_") == "cafe_"