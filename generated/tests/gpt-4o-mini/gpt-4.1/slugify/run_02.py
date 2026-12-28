import pytest
from implementation import slugify

class TestSlugify:
    
    @pytest.mark.parametrize("input_string, expected_output", [
        ("Hello, World!", "hello-world"),
        ("Madam, I'm Adam", "madamimadam"),
        ("StUdLy CaPs", "StUdLy-CaPs"),
        ("Call me maybe", "call-me"),
        ("你好，世界", "你好-shi-jie"),
        ("  foo   bar  ", "foo-bar"),
        ("", None),
        ("!!!", None),
        ("   ", None),
    ])
    def test_slugify_happy_paths(self, input_string, expected_output):
        assert slugify(input_string) == expected_output

    def test_slugify_with_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_slugify_lowercase_option(self):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_slugify_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=5) == "call"
        assert slugify("Call me maybe", truncate=2) == None

    def test_slugify_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

    def test_slugify_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")

    def test_slugify_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=0)
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=-1)

    def test_slugify_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Hello World", ignore=123)

    def test_slugify_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_slugify_repeated_separators(self):
        assert slugify("foo  bar", separator="-") == "foo-bar"
        assert slugify("foo---bar", separator="-") == "foo-bar"