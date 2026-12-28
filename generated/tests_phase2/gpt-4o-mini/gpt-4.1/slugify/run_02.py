import pytest
from implementation import slugify

class TestSlugify:
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long sentence that should be truncated", truncate=20) == "this-is-a-long"
        assert slugify("Short", truncate=3) == "sho"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
        assert slugify("Madam, I'm Adam", ignore=["'"]) == "madam-im-adam"

    def test_slugification_with_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"

    def test_slugification_with_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugification_with_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_slugification_with_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")
        with pytest.raises(ValueError):
            slugify("Hello World", separator=None)

    def test_slugification_with_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=0)
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=-5)

    def test_slugification_with_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify(None)

    def test_slugification_with_unicode(self):
        assert slugify("Café", ignore=["é"]) == "café"
        assert slugify("naïve", ignore=["ï"]) == "naive"