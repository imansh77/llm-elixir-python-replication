import json
import os
import pytest
from implementation import slugify

# Fixture to create a temporary slugify_data.json file
@pytest.fixture(scope="module")
def translit_data(tmp_path_factory):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "252": "u",
    }
    data_dir = tmp_path_factory.mktemp("data")
    data_file = data_dir / "slugify_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return str(data_file)

# Override the _TRANSLIT_MAP in the implementation for testing
@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, translit_data):
    def mock_load():
        with open(translit_data, encoding="utf-8") as f:
            return json.load(f)
    monkeypatch.setattr("implementation._load_transliteration_map", mock_load)
    # Reload the map
    monkeypatch.setattr("implementation._TRANSLIT_MAP", mock_load())

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_whitespace_only(self):
        assert slugify("  \t\n  ") is None

    def test_simple_ascii(self):
        assert slugify("Hello World") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_custom_separator(self):
        assert slugify("hello world", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("hello world", separator="") == "helloworld"

    def test_leading_trailing_spaces(self):
        assert slugify("  hello  world  ") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello    world") == "hello-world"

    def test_punctuation_removal(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_numbers_preserved(self):
        assert slugify("123 test 456") == "123-test-456"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        assert slugify("é") == "e"

    def test_chinese_transliteration(self):
        assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignore(self):
        assert slugify("你好", ignore=["你"]) == "你-hao"

    def test_unicode_with_ignore_list(self):
        assert slugify("你好", ignore=["你", "好"]) == "你好"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"

class TestSlugifyTruncate:
    def test_truncate_longer_than_slug(self):
        assert slugify("hello world", truncate=20) == "hello-world"

    def test_truncate_exact_length(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_truncate_middle_word(self):
        assert slugify("hello world", truncate=8) == "hello"

    def test_truncate_very_short(self):
        assert slugify("hello world", truncate=2) == "he"

    def test_truncate_single_word(self):
        assert slugify("hello", truncate=3) == "hel"

    def test_truncate_empty_result(self):
        assert slugify("hello", truncate=1) is None

class TestSlugifyIgnore:
    def test_ignore_single_char(self):
        assert slugify("hello-world", ignore="-") == "hello-world"

    def test_ignore_multiple_chars(self):
        assert slugify("hello*world", ignore="*") == "hello*world"

    def test_ignore_list(self):
        assert slugify("hello*world", ignore=["*", "o"]) == "hello*world"

    def test_ignore_non_alnum(self):
        assert slugify("hello!world", ignore="!") == "hello!world"

    def test_ignore_unicode(self):
        assert slugify("你好", ignore="好") == "ni-好"

class TestSlugifyEdgeCases:
    def test_all_ignored_chars(self):
        assert slugify("!!!", ignore="!") == "!!!"

    def test_all_ignored_chars_with_truncate(self):
        assert slugify("!!!", ignore="!", truncate=2) == "!!"

    def test_mixed_ignored_and_valid(self):
        assert slugify("a!b!c", ignore="!") == "a!b!c"

    def test_separator_in_ignore(self):
        assert slugify("hello-world", ignore="-", separator="_") == "hello-world"

    def test_separator_same_as_ignored(self):
        assert slugify("hello-world", ignore="-") == "hello-world"

class TestSlugifyValidation:
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_empty(self):
        with pytest.raises(ValueError):
            slugify("hello", separator="")

    def test_invalid_separator_non_string(self):
        with pytest.raises(ValueError):
            slugify("hello", separator=123)

    def test_invalid_truncate_zero(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate=0)

    def test_invalid_truncate_negative(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate=-1)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("hello", ignore=123)

    def test_invalid_truncate_type(self):
        with pytest.raises(ValueError):
            slugify("hello", truncate="invalid")