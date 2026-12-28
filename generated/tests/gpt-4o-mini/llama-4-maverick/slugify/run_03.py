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
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_transliteration(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_edge_cases(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None
        assert slugify("   foo   bar  ") == "foo-bar"
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_truncation(self, transliteration_data):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is"
        assert slugify("This is a test string", truncate=2) == "this"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"
        assert slugify("Hello, World!", ignore=["H", "W"]) == "H-e-l-l-o-W-o-r-l-d"
    
    def test_lowercase_option(self, transliteration_data):
        assert slugify("Hello, World!", lowercase=True) == "hello-world"
        assert slugify("Hello, World!", lowercase=False) == "Hello-World"
    
    def test_custom_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你好"
        assert slugify("你好 Hello", ignore=["你"]) == "你好-hello"