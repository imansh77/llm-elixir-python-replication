import json
import os
import pytest
from implementation import slugify

# Fixture to create a temporary slugify_data.json file for testing
@pytest.fixture
def translit_map_file(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return file_path

# Override the module-level _TRANSLIT_MAP for testing
@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, translit_map_file):
    def mock_load():
        with open(translit_map_file, encoding='utf-8') as f:
            return json.load(f)
    monkeypatch.setattr('implementation._load_transliteration_map', mock_load)
    # Reload the map
    monkeypatch.setattr('implementation._TRANSLIT_MAP', mock_load())

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_whitespace_only(self):
        assert slugify("   \t\n") is None

    def test_basic_conversion(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("Call me maybe", truncate=2) is None

    def test_ignore_chars(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration(self):
        assert slugify("éü") == "eu"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self):
        assert slugify("foo---bar") == "foo-bar"

    def test_ignore_single_char(self):
        assert slugify("a!b!c", ignore="!") == "a!b!c"

    def test_ignore_multiple_chars(self):
        assert slugify("a!b@c", ignore=["!", "@"]) == "a!b@c"

    def test_truncate_exact_length(self):
        assert slugify("abc def", truncate=7) == "abc-def"

    def test_truncate_no_break_words(self):
        assert slugify("abc def", truncate=5) == "abc"

    def test_no_lowercase(self):
        assert slugify("ABC", lowercase=False) == "ABC"

    def test_custom_separator_multichar(self):
        assert slugify("a b c", separator="...") == "a...b...c"

class TestSlugifyInputValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("test", separator="")

    def test_invalid_separator_non_string(self):
        with pytest.raises(ValueError):
            slugify("test", separator=123)

    def test_invalid_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=0)

    def test_invalid_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=-1)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)

    def test_invalid_ignore_list_item_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=[1, 2, 3])

class TestSlugifyUnicodeHandling:
    def test_chinese_transliteration(self):
        assert slugify("你好") == "ni-hao"

    def test_mixed_language(self):
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_unicode_normalization_compatibility(self):
        assert slugify("café") == slugify("cafe\u0301")

    def test_unicode_ignored_chars(self):
        assert slugify("éü", ignore="é") == "éu"