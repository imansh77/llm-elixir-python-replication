import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

class TestSlugify:
    
    def test_slugify_happy_path(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_slugify_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugify_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_slugify_ignore_characters(self):
        assert slugify("Hello, World!", ignore=["H", "W"]) == "Hhello-Wworld"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_slugify_truncate(self):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is-a"
        assert slugify("This is a test string", truncate=2) is None

    def test_slugify_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)
        with pytest.raises(ValueError):
            slugify("Test", truncate="invalid")

    def test_slugify_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify(None)

    def test_slugify_mixed_language_input(self, transliteration_data):
        assert slugify("你好, World!", ignore=["你"]) == "你好-world"
        assert slugify("你好, 世界", ignore=["你", "好"]) == "你好-shi-jie"