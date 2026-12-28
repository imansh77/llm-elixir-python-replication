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

    def test_slugification_with_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string", truncate=10) == "this-is-a"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 世界", ignore=["世"]) == "hello-shijie"

    def test_empty_and_invalid_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello, World!   ") == "hello-world"

    def test_slugification_with_non_ascii_characters(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Café") == "cafe"

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Hello@World!") == "hello-world"
        assert slugify("Good#Morning!") == "good-morning"

    def test_slugification_with_mixed_language(self, transliteration_data):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Bonjour, 你好") == "bonjour-ni-hao"

    def test_slugification_with_various_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World", separator=" ") == "hello world"

    def test_slugification_with_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_slugification_with_truncation_edge_cases(self, transliteration_data):
        assert slugify("Hello World", truncate=1) == "h"
        assert slugify("Hello World", truncate=2) == "he"
        assert slugify("Hello World", truncate=3) == "hel"