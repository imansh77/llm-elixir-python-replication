import json
import os
import pytest
from implementation import slugify

# Fixture for creating a temporary transliteration map file
@pytest.fixture
def translit_map_file(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(file_path)

# Override the transliteration map path for testing
@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, translit_map_file):
    monkeypatch.setattr('implementation._load_transliteration_map', lambda: json.load(open(translit_map_file, encoding='utf-8')))

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_basic_conversion(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_no_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_leading_trailing_spaces(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self):
        assert slugify("hello---world") == "hello-world"

class TestSlugifyTruncate:
    def test_truncate_no_break_words(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_too_small(self):
        assert slugify("hello world", truncate=1) is None

    def test_truncate_exact_length(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_truncate_longer_than_slug(self):
        assert slugify("hello", truncate=10) == "hello"

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        assert slugify("你好，世界", ignore="你") == "你hao-shi-jie"

    def test_ignore_multiple_chars(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_ignore_punctuation(self):
        assert slugify("hello!world", ignore="!") == "hello!world"

    def test_ignore_non_alnum(self):
        assert slugify("test@test", ignore="@") == "test@test"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        assert slugify("é") == "e"

    def test_unicode_phrase(self):
        assert slugify("你好") == "ni-hao"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_all_ignored_chars(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_ignore_chars_with_transliteration(self):
        assert slugify("é!", ignore="!") == "e!"

    def test_truncate_after_ignore(self):
        assert slugify("hello!world", ignore="!", truncate=5) == "hello"

    def test_separator_in_ignore(self):
        assert slugify("hello-world", ignore="-") == "hello-world"

class TestSlugifyValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("hello", separator="")

    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate=0)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=123)