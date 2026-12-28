import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(monkeypatch):
    monkeypatch.setattr('implementation.load_transliteration_data', lambda: {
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
        assert slugify("This is a long sentence that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

    def test_slugification_with_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_slugification_with_empty_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Café, crème brûlée!") == "cafe-creme-brulee"
        assert slugify("Hello @ World #2023") == "hello-world-2023"

    def test_slugification_with_non_ascii(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Привет мир") == "privet-mir"

    def test_slugification_with_mixed_language(self, transliteration_data):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Hello 你好", ignore=["你", "好"]) == "hello-你好"

    def test_slugification_with_lowercase_option(self, transliteration_data):
        assert slugify("Hello, World!", lowercase=True) == "hello-world"
        assert slugify("Hello, World!", lowercase=False) == "Hello-World"

    def test_slugification_with_edge_case_truncate(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) == "he"