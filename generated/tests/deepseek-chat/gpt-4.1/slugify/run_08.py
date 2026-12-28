import pytest
from implementation import slugify
from unittest.mock import mock_open, patch
import json

# Fixture for testing with different transliteration mappings
@pytest.fixture
def mock_translit_map(tmp_path):
    def _mock_translit_map(mapping):
        data_file = tmp_path / "slugify_data.json"
        data_file.write_text(json.dumps(mapping))
        with patch("implementation._load_transliteration_map") as mock_load:
            mock_load.return_value = mapping
            return str(data_file)
    return _mock_translit_map

class TestSlugifyBasic:
    def test_english_text_default_options(self):
        assert slugify("Hello World") == "hello-world"
    
    def test_mixed_case_default_lowercase(self):
        assert slugify("StUdLy CaPs") == "studly-caps"
    
    def test_preserve_case_when_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    
    def test_punctuation_removal_default(self):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_empty_string_returns_none(self):
        assert slugify("") is None
    
    def test_only_punctuation_returns_none(self):
        assert slugify("!@#$%") is None
    
    def test_leading_trailing_spaces_trimmed(self):
        assert slugify("  foo  bar  ") == "foo-bar"
    
    def test_repeated_separators_collapsed(self):
        assert slugify("foo----bar") == "foo-bar"

class TestSlugifyOptions:
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
    
    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"
    
    def test_truncate_to_fit_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"
    
    def test_truncate_too_small_returns_none(self):
        assert slugify("Hello", truncate=1) is None
    
    def test_ignore_single_char(self):
        assert slugify("Hello/World", ignore="/") == "hello/world"
    
    def test_ignore_list_of_chars(self):
        assert slugify("Hello/World!", ignore=["/", "!"]) == "hello/world!"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_translit_map):
        mock_map = {"20320": "Ni ", "22909": "Hao "}
        mock_translit_map(mock_map)
        assert slugify("你好") == "ni-hao"
    
    def test_with_partial_ignore(self, mock_translit_map):
        mock_map = {"20320": "Ni ", "22909": "Hao "}
        mock_translit_map(mock_map)
        assert slugify("你好世界", ignore=["你"]) == "你-hao-shi-jie"
    
    def test_normalization_accents(self, mock_translit_map):
        mock_map = {"233": "e"}
        mock_translit_map(mock_map)
        assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_non_string_input_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify(123)
    
    def test_invalid_separator_raises_valueerror(self):
        with pytest.raises(ValueError):
            slugify("test", separator="")
    
    def test_invalid_truncate_raises_valueerror(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=0)
    
    def test_invalid_ignore_type_raises_typeerror(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)
    
    def test_repeated_ignored_chars(self):
        assert slugify("a...b...c", ignore=".") == "a.b.c"
    
    def test_whitespace_only_input_returns_none(self):
        assert slugify("   ") is None