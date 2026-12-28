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
        assert slugify("A B C D E F G H I J K L M N O P Q R S T U V W X Y Z", truncate=5) == "a-b-c-d-e"

    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   Hello   World   ") == "hello-world"
        assert slugify("   Hello   World   ", separator="_") == "hello_world"

    def test_special_characters(self):
        assert slugify("Café", ignore=["é"]) == "café"
        assert slugify("Café!", separator="_") == "cafe_"
        assert slugify("Café au lait", separator=" ") == "cafe au lait"

    def test_unicode_handling(self):
        assert slugify("你好") == "ni-hao"
        assert slugify("Привет мир") == "privet-mir"
        assert slugify("こんにちは") == "konnichiwa"

    def test_lowercase_option(self):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_multiple_ignore_characters(self):
        assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_separator_option(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"