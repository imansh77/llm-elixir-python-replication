import pytest
from unittest.mock import mock_open, patch
from implementation import slugify


@pytest.fixture
def mock_slugify_data():
    return {
        "20320": "Ni ",  # 你
        "22909": "Hao ",  # 好
        "233": "e",      # é
        "252": "u",      # ü
    }


class TestSlugifyBasic:
    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_basic_english(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_mixed_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_whitespace_handling(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_truncation(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"


class TestSlugifyUnicode:
    def test_unicode_transliteration(self, mock_slugify_data):
        with patch("implementation._load_transliteration_map", return_value=mock_slugify_data):
            assert slugify("你好") == "ni-hao"

    def test_unicode_with_ignored_chars(self, mock_slugify_data):
        with patch("implementation._load_transliteration_map", return_value=mock_slugify_data):
            assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_accented_characters(self, mock_slugify_data):
        with patch("implementation._load_transliteration_map", return_value=mock_slugify_data):
            assert slugify("Café") == "cafe"
            assert slugify("über") == "uber"


class TestSlugifyEdgeCases:
    def test_truncate_too_small(self):
        assert slugify("Hello World", truncate=1) is None

    def test_truncate_exact_length(self):
        assert slugify("hello world", truncate=11) == "hello-world"

    def test_ignore_special_chars(self):
        assert slugify("a@b#c", ignore="@#") == "a@b#c"

    def test_ignore_list(self):
        assert slugify("a@b#c", ignore=["@", "#"]) == "a@b#c"

    def test_no_transliteration_map(self):
        with patch("implementation._load_transliteration_map", return_value={}):
            assert slugify("你好") == ""


class TestSlugifyValidation:
    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_type(self):
        with pytest.raises(TypeError):
            slugify("test", separator=123)

    def test_invalid_lowercase_type(self):
        with pytest.raises(TypeError):
            slugify("test", lowercase="yes")

    def test_invalid_truncate_type(self):
        with pytest.raises(TypeError):
            slugify("test", truncate="long")

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)

    def test_invalid_ignore_list_item_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=["a", 123])