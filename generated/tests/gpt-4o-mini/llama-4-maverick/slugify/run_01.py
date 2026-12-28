import pytest
import json
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return json_file

class TestSlugify:
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long sentence that should be truncated", truncate=20) == "this-is-a-long"

    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"

    def test_empty_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None

    def test_whitespace_handling(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None

    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好 Hello") == "ni-hao-hello"
        assert slugify("Hello 你好", lowercase=False) == "Hello-ni-hao"

    def test_special_characters(self, transliteration_data):
        assert slugify("Café & Restaurant") == "cafe-restaurant"
        assert slugify("100% Pure") == "100-pure"

    def test_truncate_edge_cases(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) is None
        assert slugify("Hello World", truncate=5) == "hello"

    def test_separator_customization(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"

    def test_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"