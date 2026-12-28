import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(monkeypatch):
    # Mock the transliteration data for testing
    mock_data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    monkeypatch.setattr('implementation.load_transliteration_data', lambda _: mock_data)

class TestSlugify:
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long sentence that should be truncated", truncate=15) == "this-is-a"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 世界", ignore=["世"]) == "hello-shi-jie"

    def test_edge_cases(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   Hello   World   ") == "hello-world"
        assert slugify("Hello   World!!!") == "hello-world"

    def test_slugification_with_custom_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello   World", separator="*") == "hello*world"

    def test_slugification_with_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_slugification_with_non_ascii(self, transliteration_data):
        assert slugify("你好，世界") == "ni-hao-shi-jie"
        assert slugify("Café", ignore=["é"]) == "café"