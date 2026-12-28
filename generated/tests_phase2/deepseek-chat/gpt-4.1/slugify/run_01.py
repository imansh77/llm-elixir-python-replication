import json
import os
import pytest
from implementation import slugify

# Fixture to create a temporary transliteration map file
@pytest.fixture
def translit_map_file(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(file_path)

# Monkeypatch the transliteration map loading
@pytest.fixture(autouse=True)
def patch_translit_map(monkeypatch, translit_map_file):
    def mock_load():
        with open(translit_map_file, encoding='utf-8') as f:
            return json.load(f)
    monkeypatch.setattr('implementation._load_transliteration_map', mock_load)

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_basic_ascii(self):
        assert slugify("Hello World") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_leading_trailing_spaces(self):
        assert slugify("  hello  world  ") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello    world") == "hello-world"

    def test_non_ascii_transliteration(self):
        assert slugify("é") == "e"
        assert slugify("ü") == "u"

    def test_ignore_chars(self):
        assert slugify("hello!world", ignore="!") == "hello!world"

    def test_ignore_list(self):
        assert slugify("hello!world", ignore=["!"]) == "hello!world"

    def test_truncate(self):
        assert slugify("hello world", truncate=8) == "hello"

    def test_truncate_small(self):
        assert slugify("hello world", truncate=2) is None

    def test_truncate_exact(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_chinese_transliteration(self):
        assert slugify("你好") == "ni-hao"

    def test_chinese_with_ignore(self):
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_combined_chars(self):
        assert slugify("café") == "cafe"

    def test_unicode_normalization(self):
        assert slugify("café") == slugify("cafe\u0301")

    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("hello", separator="")

    def test_invalid_truncate(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate=0)
        with pytest.raises(ValueError):
            slugify("hello", truncate=-1)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=123)

    def test_result_strips_separators(self):
        assert slugify("-hello-") == "hello"

    def test_result_strips_custom_separators(self):
        assert slugify("_hello_", separator="_") == "hello"

    def test_no_valid_chars_after_clean(self):
        assert slugify("!!!") is None

    def test_truncate_no_valid_words(self):
        assert slugify("a b c", truncate=1) is None

    def test_ignore_non_alphanumeric(self):
        assert slugify("a!b@c#", ignore="@") == "ab@c"

    def test_ignore_multiple_chars(self):
        assert slugify("a!b@c#", ignore=["!", "@"]) == "a!b@c"

    def test_ignore_unicode_chars(self):
        assert slugify("你好", ignore="好") == "ni-好"

    def test_ignore_unicode_list(self):
        assert slugify("你好", ignore=["你", "好"]) == "你好"