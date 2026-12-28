import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(mocker):
    mocker.patch("implementation.load_transliteration_data", return_value={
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

    def test_slugification_with_custom_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("A B C", separator=" ") == "a b c"

    def test_empty_and_invalid_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World   ") == "hello-world"

    def test_slugification_with_mixed_language(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_slugification_with_non_string_input(self):
        with pytest.raises(TypeError, match="Input must be a string."):
            slugify(123)
        with pytest.raises(TypeError, match="Input must be a string."):
            slugify(None)

    def test_slugification_with_small_truncate_values(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) is None
        assert slugify("Hello World", truncate=3) == "hel"

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Café, crème brûlée!") == "cafe-creme-brulee"
        assert slugify("Hello @ World!") == "hello-world"