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
        assert slugify("Hello, World!", separator="-") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a test of truncation", truncate=10) == "this-is-a"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

    def test_edge_cases(self, transliteration_data):
        assert slugify("", separator="-") is None
        assert slugify("!!!", separator="-") is None
        assert slugify("   ", separator="-") is None
        assert slugify("   Hello   World   ", separator="-") == "hello-world"

    def test_slugification_with_special_characters(self, transliteration_data):
        assert slugify("Café", separator="-") == "cafe"
        assert slugify("Café & Co.", separator="-") == "cafe-co"
        assert slugify("100% Pure", separator="_") == "100_pure"

    def test_slugification_with_multiple_separators(self, transliteration_data):
        assert slugify("Hello   World", separator="-") == "hello-world"
        assert slugify("Hello---World", separator="-") == "hello-world"

    def test_slugification_with_lowercase_option(self, transliteration_data):
        assert slugify("Hello, World!", lowercase=True) == "hello-world"
        assert slugify("Hello, World!", lowercase=False) == "Hello-World"

    def test_slugification_with_non_ascii(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_slugification_with_truncation_edge_cases(self, transliteration_data):
        assert slugify("Hello World", truncate=1) is None
        assert slugify("Hello World", truncate=2) == "hello"
        assert slugify("Hello World", truncate=5) == "hello"