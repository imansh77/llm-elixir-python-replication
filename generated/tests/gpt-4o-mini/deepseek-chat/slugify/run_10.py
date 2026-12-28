import pytest
import json
from implementation import slugify

@pytest.fixture
def translit_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    json_file = tmp_path / "slugify_data.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return json_file

class TestSlugify:
    
    def test_basic_slugification(self, translit_data):
        assert slugify("Hello, World!", separator="-") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncation(self, translit_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=5) == "call"
    
    def test_ignore_characters(self, translit_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["o"]) == "hell-wrld"
    
    def test_empty_input(self, translit_data):
        assert slugify("") is None
        assert slugify("!!!") is None
    
    def test_whitespace_handling(self, translit_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   ") is None
    
    def test_mixed_language_input(self, translit_data):
        assert slugify("你好") == "ni-hao"
        assert slugify("Hello 你好") == "hello-ni-hao"
    
    def test_special_characters(self, translit_data):
        assert slugify("Café & Restaurant") == "cafe-restaurant"
        assert slugify("100% Pure") == "100-pure"
    
    def test_case_handling(self, translit_data):
        assert slugify("Mixed CASE") == "mixed-case"
        assert slugify("Mixed CASE", lowercase=False) == "Mixed-CASE"
    
    def test_truncate_edge_cases(self, translit_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) == "he"
        assert slugify("Hello World", truncate=3) == "hel"
    
    def test_invalid_characters(self, translit_data):
        assert slugify("!@#$%^&*()") is None
        assert slugify("1234!@#$") == "1234"