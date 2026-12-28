import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data(tmp_path):
    """Fixture to create a mock transliteration data file."""
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(file_path)

class TestSlugify:
    def test_basic_slugification(self, transliteration_data):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncation(self, transliteration_data):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self, transliteration_data):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, 世界!", ignore=["世"]) == "hello-世"

    def test_empty_and_invalid_inputs(self, transliteration_data):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self, transliteration_data):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World!   ") == "hello-world"

    def test_slugification_with_non_ascii_characters(self, transliteration_data):
        assert slugify("Café", separator="_") == "cafe"
        assert slugify("München", lowercase=False) == "München"

    def test_slugification_with_invalid_types(self):
        with pytest.raises(TypeError):
            slugify(123)
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)

    def test_slugification_with_no_valid_slug(self, transliteration_data):
        assert slugify("!!!", ignore=["!"]) is None
        assert slugify("1234", ignore=["1", "2", "3", "4"]) is None