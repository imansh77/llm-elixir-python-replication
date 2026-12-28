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
    return str(json_file)

class TestSlugify:
    
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!", separator='-', lowercase=True) == "hello-world"
        assert slugify("Madam, I'm Adam", separator="", lowercase=True) == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a test of truncation", truncate=10) == "this-is-a"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 你好!", ignore=["你"]) == "hello-你好"

    def test_slugification_with_edge_cases(self, transliteration_data):
        assert slugify("", separator='-', lowercase=True) is None
        assert slugify("!!!", separator='-', lowercase=True) is None
        assert slugify("   ", separator='-', lowercase=True) is None
        assert slugify("  foo   bar  ", separator='-', lowercase=True) == "foo-bar"
        assert slugify("  foo   bar  ", separator='_', lowercase=True) == "foo_bar"

    def test_slugification_with_mixed_languages(self, transliteration_data):
        assert slugify("你好, World!", separator='-', lowercase=True) == "ni-hao-world"
        assert slugify("Hello 你好", separator='-', lowercase=False) == "Hello-ni-hao"

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Café, crème brûlée!", separator='-', lowercase=True) == "cafe-creme-brulee"
        assert slugify("Café, crème brûlée!", separator='_', lowercase=False) == "Café_crème_brûlée"

    def test_slugification_with_various_separators(self, transliteration_data):
        assert slugify("Hello World", separator='_') == "hello_world"
        assert slugify("Hello World", separator=' ') == "hello world"