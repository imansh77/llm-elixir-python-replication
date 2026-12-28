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
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return json_file

class TestSlugify:
    
    def test_basic_slugification(self, translit_data):
        assert slugify("Hello, World!", separator="-") == "hello-world"
    
    def test_custom_separator(self, translit_data):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    
    def test_preserve_case(self, translit_data):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_truncation(self, translit_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_ignore_characters(self, translit_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    
    def test_empty_input(self, translit_data):
        assert slugify("") is None
    
    def test_punctuation_only_input(self, translit_data):
        assert slugify("!!!") is None
    
    def test_leading_trailing_whitespace(self, translit_data):
        assert slugify("  foo   bar  ") == "foo-bar"
    
    def test_mixed_language_input(self, translit_data):
        assert slugify("你好") == "ni-hao"
    
    def test_invalid_characters(self, translit_data):
        assert slugify("!!!@#$%^&*()") is None
    
    def test_truncate_with_small_value(self, translit_data):
        assert slugify("Hello World", truncate=1) is None
    
    def test_ignore_with_non_ascii(self, translit_data):
        assert slugify("Hello 你好", ignore=["你"]) == "hello-你好"
    
    def test_no_transliteration_file(self, monkeypatch):
        monkeypatch.setattr('builtins.open', lambda *args, **kwargs: (_ for _ in ()).throw(FileNotFoundError))
        assert slugify("Hello, World!") == "hello-world"
    
    def test_type_error_on_non_string_input(self, translit_data):
        with pytest.raises(TypeError):
            slugify(123)