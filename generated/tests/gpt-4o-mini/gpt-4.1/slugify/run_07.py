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

@pytest.fixture(autouse=True)
def setup_transliteration_map(monkeypatch, transliteration_data):
    monkeypatch.setattr(os.path, 'join', lambda *args: str(transliteration_data))
    from implementation import _load_transliteration_map
    _load_transliteration_map()

class TestSlugify:
    def test_basic_slugification(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_slugification_with_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("This is a long string that should be truncated", truncate=20) == "this-is-a-long"

    def test_slugification_with_ignore(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

    def test_empty_and_invalid_inputs(self):
        assert slugify("") is None
        assert slugify("!!!") is None
        assert slugify("   ") is None

    def test_slugification_with_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"
        assert slugify("   Hello   World!   ") == "hello-world"

    def test_slugification_with_repeated_whitespace(self):
        assert slugify("foo    bar") == "foo-bar"
        assert slugify("foo     bar") == "foo-bar"

    def test_slugification_with_non_ascii_characters(self):
        assert slugify("你好") == "ni-hao"
        assert slugify("Café") == "cafe"

    def test_slugification_with_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Hello, World!", separator="")
        with pytest.raises(ValueError):
            slugify("Hello, World!", separator=None)

    def test_slugification_with_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello, World!", truncate=0)
        with pytest.raises(ValueError):
            slugify("Hello, World!", truncate=-1)
        with pytest.raises(ValueError):
            slugify("Hello, World!", truncate="ten")

    def test_slugification_with_mixed_language(self):
        assert slugify("Hello 你好") == "hello-ni-hao"
        assert slugify("Hello 你好", ignore=["你", "好"]) == "hello-你好"