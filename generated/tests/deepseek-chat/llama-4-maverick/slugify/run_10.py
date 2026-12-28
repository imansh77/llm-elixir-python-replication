import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",  # 你
        "22909": "Hao ",  # 好
        "233": "e",  # é
        "246": "o",  # ö
    }

# Fixture to mock the file read
@pytest.fixture
def mock_file(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        yield

@pytest.mark.usefixtures("mock_file")
class TestSlugify:
    def test_basic_conversion(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%") is None

    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_transliteration(self):
        assert slugify("éö") == "eo"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_separators(self):
        assert slugify("foo---bar") == "foo-bar"

    def test_truncate_too_small(self):
        assert slugify("hello world", truncate=1) is None

    def test_ignore_as_string(self):
        assert slugify("hello@world", ignore="@") == "hello@world"

    def test_ignore_as_list(self):
        assert slugify("hello@world", ignore=["@"]) == "hello@world"

    def test_mixed_language_input(self):
        assert slugify("你好hello") == "ni-haohello"

    def test_no_valid_characters_after_processing(self):
        assert slugify("???", ignore=[]) is None

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"

    def test_combined_diacritics(self):
        assert slugify("café") == "cafe"

    def test_complex_ignore_pattern(self):
        assert slugify("a@b#c", ignore=["@", "#"]) == "a@b#c"

    def test_truncate_exact_length(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_truncate_mid_word(self):
        assert slugify("hello world", truncate=8) == "hello"

    def test_non_ascii_with_ignore(self):
        assert slugify("你好world", ignore=["好"]) == "ni-好world"