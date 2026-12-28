import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a test of truncation", truncate=15) == "this-is-a-test"
        assert slugify("Short", truncate=3) == "sho"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
        assert slugify("Madam, I'm Adam", ignore=["a"]) == "m-d-m, I'm Adam"

    def test_slugification_with_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("A B C", separator=" ") == "a b c"

    def test_slugification_with_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugification_with_only_punctuation(self):
        assert slugify("!!!???") is None

    def test_slugification_with_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_slugification_with_mixed_language(self):
        assert slugify("你好 Hello") == "ni-hao-hello"
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你"

    def test_slugification_with_non_ascii_characters(self):
        assert slugify("Café") == "cafe"
        assert slugify("façade") == "facade"

    def test_slugification_with_combined_options(self):
        assert slugify("Hello, World!", separator="_", lowercase=False, truncate=10) == "Hello_World"
        assert slugify("This is a test", separator="-", ignore=["a"], truncate=10) == "this-is"

    def test_slugification_with_no_valid_slug(self):
        assert slugify("   ") is None
        assert slugify("!!!") is None