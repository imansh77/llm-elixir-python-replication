import pytest
from implementation import slugify


@pytest.fixture
def mock_transliteration_map(monkeypatch):
    """Fixture to mock the transliteration map for consistent testing."""
    mock_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
    }
    monkeypatch.setattr("implementation._TRANSLITERATION_MAP", mock_map)


class TestSlugifyBasic:
    """Tests for basic slugify functionality."""

    def test_simple_string(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_whitespace_only(self):
        assert slugify("   ") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"


class TestSlugifyOptions:
    """Tests for slugify with various options."""

    def test_custom_separator(self):
        assert slugify("Hello, World!", separator="_") == "hello_world"

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_false(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_truncate_small(self):
        assert slugify("Call me maybe", truncate=2) == ""

    def test_truncate_exact_length(self):
        assert slugify("hello-world", truncate=11) == "hello-world"


class TestSlugifyUnicode:
    """Tests for Unicode handling and transliteration."""

    def test_unicode_transliteration(self, mock_transliteration_map):
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_unicode_with_ignore(self, mock_transliteration_map):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"


class TestSlugifyEdgeCases:
    """Tests for edge cases and error handling."""

    def test_non_string_input(self):
        with pytest.raises(TypeError):
            slugify(123)  # type: ignore

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("test", ignore=123)  # type: ignore

    def test_negative_truncate(self):
        with pytest.raises(ValueError):
            slugify("test", truncate=-1)

    def test_mixed_language(self, mock_transliteration_map):
        assert slugify("Hello 你好") == "hello-ni-hao"

    def test_all_ignored_chars(self):
        assert slugify("!!!", ignore="!") == "!!!"


class TestSlugifyTruncation:
    """Tests for truncation behavior."""

    def test_truncate_mid_word(self):
        assert slugify("hello world", truncate=7) == "hello"

    def test_truncate_exact_word_boundary(self):
        assert slugify("hello world", truncate=5) == "hello"

    def test_truncate_no_separator(self):
        assert slugify("hello", separator="", truncate=3) == "hel"