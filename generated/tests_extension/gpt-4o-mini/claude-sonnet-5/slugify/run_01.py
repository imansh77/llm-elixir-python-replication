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
    monkeypatch.setattr('implementation._load_transliteration_map', lambda: {int(k): v for k, v in mock_data.items()})

class TestSlugify:
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that needs truncation", truncate=20) == "this-is-a-long"

    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_edge_cases(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("  foo   bar  ", separator="_") == "foo_bar"

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(ValueError):
            slugify("Test", truncate="not_an_integer")
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)

    def test_lowercase_option(self):
        assert slugify("Mixed CASE", lowercase=True) == "mixed-case"
        assert slugify("Mixed CASE", lowercase=False) == "Mixed-CASE"

    def test_multiple_ignore_options(self):
        assert slugify("Hello, 你好!", ignore=["你", "好"]) == "hello-你好"
        assert slugify("Hello, 你好!", ignore=["你", "好", " "]) == "hello-你好"

    def test_transliteration(self):
        assert slugify("你好") == "ni-hao"
        assert slugify("Hello 你好!") == "hello-ni-hao"

    def test_truncate_with_ignore(self):
        assert slugify("Hello 你好!", truncate=5, ignore=["你"]) == "hello-你"