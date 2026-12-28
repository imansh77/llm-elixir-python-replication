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
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"
    
    def test_truncation(self, transliteration_data):
        assert slugify("This is a test of truncation", truncate=10) == "this-is-a"
        assert slugify("Another test case", truncate=5) == "another"
    
    def test_empty_input(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_whitespace_handling(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Test", separator="")
        with pytest.raises(ValueError):
            slugify("Test", separator=None)
    
    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Test", truncate=0)
        with pytest.raises(ValueError):
            slugify("Test", truncate=-1)
    
    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Test", ignore=123)
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)