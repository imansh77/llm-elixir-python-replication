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
    
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_truncation(self):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is"
        assert slugify("This is a test string", truncate=20) == "this-is-a-test"

    def test_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_special_characters(self):
        assert slugify("Café") == "cafe"
        assert slugify("Café & Co.") == "cafe-co"
    
    def test_case_handling(self):
        assert slugify("Mixed CASE") == "mixed-case"
        assert slugify("Mixed CASE", lowercase=False) == "Mixed-CASE"

    def test_ignore_with_special_characters(self):
        assert slugify("Café & Co.", ignore=["&"]) == "cafe-&-co"
        assert slugify("Café & Co.", ignore=["Café"]) == "Café-co"

    def test_truncate_with_ignore(self):
        assert slugify("This is a test string", truncate=10, ignore=["is"]) == "this-is"
        assert slugify("This is a test string", truncate=5, ignore=["is"]) == "this"

    def test_non_ascii_characters(self):
        assert slugify("Héllo Wörld!") == "hello-world"
        assert slugify("München") == "munchen"