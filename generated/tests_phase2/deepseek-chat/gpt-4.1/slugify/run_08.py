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
        "246": "o"
    }
    data_file = tmp_path_factory.mktemp("data") / "slugify_data.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return str(data_file)

# Override the _TRANSLIT_MAP in the implementation
@pytest.fixture(autouse=True)
def mock_translit_map(monkeypatch, translit_data):
    def mock_load():
        with open(translit_data, encoding='utf-8') as f:
            return json.load(f)
    monkeypatch.setattr('implementation._load_transliteration_map', mock_load)
    # Reload the map
    import implementation
    implementation._TRANSLIT_MAP = mock_load()

class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_basic_ascii(self):
        assert slugify("Hello World") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs") == "studly-caps"

    def test_mixed_case_no_lowercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("Hello World", separator="") == "helloworld"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self):
        assert slugify("foo---bar") == "foo-bar"

class TestSlugifyUnicode:
    def test_unicode_transliteration(self):
        assert slugify("é") == "e"

    def test_unicode_transliteration_multiple(self):
        assert slugify("éüö") == "euo"

    def test_unicode_transliteration_ignored(self):
        assert slugify("éüö", ignore="ü") == "euö"

    def test_unicode_transliteration_ignored_list(self):
        assert slugify("éüö", ignore=["ü", "ö"]) == "eüö"

    def test_chinese_transliteration(self):
        assert slugify("你好") == "ni-hao"

    def test_chinese_transliteration_ignored(self):
        assert slugify("你好", ignore="你") == "你-hao"

class TestSlugifyTruncate:
    def test_truncate_exact_length(self):
        assert slugify("Hello World", truncate=11) == "hello-world"

    def test_truncate_middle_word(self):
        assert slugify("Hello World", truncate=8) == "hello"

    def test_truncate_small(self):
        assert slugify("Hello World", truncate=2) == "he"

    def test_truncate_single_word(self):
        assert slugify("Hello", truncate=3) == "hel"

    def test_truncate_too_small(self):
        assert slugify("Hello", truncate=1) == "h"

    def test_truncate_empty_result(self):
        assert slugify("Hello", truncate=0) is None

class TestSlugifyEdgeCases:
    def test_ignore_all(self):
        assert slugify("Hello World", ignore="Hello World") == "Hello World"

    def test_ignore_special_chars(self):
        assert slugify("Hello@World", ignore="@") == "hello@world"

    def test_ignore_multiple_chars(self):
        assert slugify("Hello@World!", ignore=["@", "!"]) == "hello@world!"

    def test_ignore_non_ascii(self):
        assert slugify("HelloüWorld", ignore="ü") == "hellouworld"

    def test_ignore_non_ascii_list(self):
        assert slugify("HelloüWorld", ignore=["ü"]) == "hellouworld"

class TestSlugifyValidation:
    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_type(self):
        with pytest.raises(ValueError):
            slugify("Hello", separator=123)

    def test_empty_separator_string(self):
        with pytest.raises(ValueError):
            slugify("Hello", separator="")

    def test_invalid_truncate_type(self):
        with pytest.raises(ValueError):
            slugify("Hello", truncate="abc")

    def test_invalid_truncate_value(self):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)

    def test_ignore_non_string_in_list(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=["a", 123])