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
    def test_slugify_basic_cases(self, input_string, expected_output):
        assert slugify(input_string) == expected_output

    def test_slugify_with_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator="") == "helloworld"

    def test_slugify_lowercase_option(self):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_slugify_truncate_option(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=5) == "call"
        assert slugify("Call me maybe", truncate=2) == None

    def test_slugify_ignore_option(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
        assert slugify("Hello, World!", ignore=["H", "W"]) == "H-e-l-l-o-W-o-r-l-d"

    def test_slugify_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Hello World", separator="")
        with pytest.raises(ValueError):
            slugify("Hello World", separator=None)

    def test_slugify_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=0)
        with pytest.raises(ValueError):
            slugify("Hello World", truncate=-1)
        with pytest.raises(ValueError):
            slugify("Hello World", truncate="ten")

    def test_slugify_invalid_ignore(self):
        with pytest.raises(TypeError):
            slugify("Hello World", ignore=123)
        with pytest.raises(TypeError):
            slugify("Hello World", ignore={})

    def test_slugify_edge_cases(self):
        assert slugify("   ", None) == None
        assert slugify("!!!", None) == None
        assert slugify("Hello!!!", " ") == "hello"
        assert slugify("你好", ignore=["你"]) == "你-hao"