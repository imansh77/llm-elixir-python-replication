import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    json_file.write_text(json.dumps(data), encoding='utf-8')
    return json_file

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!", separator="-") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_empty_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_whitespace_handling(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_truncation(self, transliteration_data):
        assert slugify("This is a test string", truncate=4) == "this"
        assert slugify("This is a test string", truncate=10) == "this-is"
        assert slugify("This is a test string", truncate=2) == ""
    
    def test_mixed_language_input(self, transliteration_data):
        assert slugify("你好，世界") == "ni-hao-shi-jie"
        assert slugify("Hello 你好") == "hello-ni-hao"
    
    def test_special_separator(self, transliteration_data):
        assert slugify("Hello World", separator="_") == "hello_world"
        assert slugify("Hello World!", separator="*") == "hello*world"
    
    def test_lowercase_option(self, transliteration_data):
        assert slugify("Hello World", lowercase=True) == "hello-world"
        assert slugify("Hello World", lowercase=False) == "Hello-World"
    
    def test_ignore_with_truncation(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好"
        assert slugify("Hello, World!", ignore=["!"], truncate=5) == "hello"