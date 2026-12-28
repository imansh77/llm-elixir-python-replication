# test_implementation.py
import pytest
import json
import os
from implementation import slugify

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("very long string that needs truncation", truncate=15) == "very-long"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo!bar", ignore="!") == "foo!bar"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("test", separator="")
    with pytest.raises(ValueError):
        slugify("test", separator=123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)
    with pytest.raises(TypeError):
        slugify("test", ignore={"key": "value"})

def test_slugify_invalid_truncate():
    with pytest.raises(ValueError):
        slugify("test", truncate=0)
    with pytest.raises(ValueError):
        slugify("test", truncate=-1)
    with pytest.raises(ValueError):
        slugify("test", truncate="string")

def test_slugify_transliteration():
    # Assuming '你好' transliterates to 'ni hao'
    assert slugify("你好") == "ni-hao"

def test_slugify_repeated_separators():
    assert slugify("foo  bar") == "foo-bar"
    assert slugify("foo---bar", separator="-") == "foo-bar"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo bar  ") == "foo-bar"
    assert slugify("-foo-bar-", separator="-") == "foo-bar"

def test_slugify_unicode_normalization():
    # Test with a character that has multiple forms (e.g., accented characters)
    assert slugify("café") == "cafe"

def test_slugify_translit_map_loading():
    # Test that the transliteration map is loaded correctly
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        translit_map = json.load(f)
    assert translit_map is not None

def test_slugify_edge_cases():
    assert slugify("a", truncate=1) == "a"
    assert slugify("ab", truncate=1) is None
    assert slugify("a b", truncate=3) == "a-b"
    assert slugify("a b c", truncate=3) == "a-b"

class TestSlugifyWithMockTranslitMap:
    @pytest.fixture
    def mock_translit_map(self, monkeypatch):
        def mock_load_transliteration_map():
            return {"233": "e"}  # Mock transliteration for 'é'
        monkeypatch.setattr('implementation._load_transliteration_map', mock_load_transliteration_map)

    def test_slugify_with_mock_translit(self, mock_translit_map):
        assert slugify("café") == "cafe"