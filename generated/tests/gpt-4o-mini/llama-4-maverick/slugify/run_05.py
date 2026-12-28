import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(monkeypatch):
    monkeypatch.setattr("implementation.TRANSLITERATION_DATA", {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    })

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 你好!", ignore=["你"]) == "hello-你好"

    def test_slugification_with_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_slugification_with_empty_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugification_with_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Café, crème brûlée!") == "cafe-creme-brulee"
        assert slugify("Hello @ World!") == "hello-world"

    def test_slugification_with_mixed_languages(self, transliteration_data):
        assert slugify("你好, World!") == "ni-hao-world"
        assert slugify("Hello 你好!") == "hello-你好"

    def test_slugification_with_custom_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"

    def test_slugification_with_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_slugification_with_truncate_edge_cases(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) is None
        assert slugify("Hello World", truncate=5) == "hello"