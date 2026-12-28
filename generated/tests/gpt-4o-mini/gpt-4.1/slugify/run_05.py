import pytest
import json
import os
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

    def test_slugification_with_truncate(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long sentence that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore="!") == "hello-world"

    def test_empty_and_invalid_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World!   ") == "hello-world"

    def test_slugification_with_non_ascii(self, transliteration_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Café") == "cafe"

    def test_slugification_with_invalid_separator(self, transliteration_data):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)

    def test_slugification_with_invalid_truncate(self, transliteration_data):
        with pytest.raises(ValueError):
            slugify("Test", truncate="not-an-integer")
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)

    def test_slugification_with_mixed_language(self, transliteration_data):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Hello 你好", ignore=["你", "好"]) == "hello你好"

    def test_slugification_with_repeated_separator(self, transliteration_data):
        assert slugify("foo---bar") == "foo-bar"
        assert slugify("foo--bar--baz") == "foo-bar-baz"