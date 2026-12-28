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

    def test_slugification_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string", truncate=10) == "this-is-a"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 你好", ignore=["你"]) == "hello-你好"

    def test_slugification_with_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("A B C", separator=" ") == "a b c"

    def test_slugification_with_empty_input(self):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_slugification_with_only_punctuation(self):
        assert slugify("!!!???") is None

    def test_slugification_with_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_slugification_with_mixed_language(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_slugification_with_diacritics(self):
        assert slugify("Café") == "cafe"
        assert slugify("naïve") == "naive"

    def test_slugification_with_small_truncate(self):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) == "he"

    def test_slugification_with_non_ascii(self):
        assert slugify("Héllo Wörld!") == "hello-world"