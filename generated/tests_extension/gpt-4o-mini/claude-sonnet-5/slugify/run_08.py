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
    monkeypatch.setattr('implementation._load_transliteration_data', lambda: mock_data)

class TestSlugify:
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that should be truncated", truncate=20) == "this-is-a-long"

    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("  foo   bar  ", separator="_") == "foo_bar"

    def test_invalid_types(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(TypeError):
            slugify("Hello", separator=123)
        with pytest.raises(TypeError):
            slugify("Hello", lowercase="yes")
        with pytest.raises(TypeError):
            slugify("Hello", truncate="ten")
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)

    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好，世界") == "ni-hao-shi-jie"
        assert slugify("Hello 你好", separator="_") == "hello_ni-hao"

    def test_preserve_case_with_ignore(self, transliteration_data):
        assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"