import pytest
from implementation import slugify
from unittest.mock import mock_open, patch

# Fixture to mock the slugify_data.json file
@pytest.fixture
def mock_transliteration_map():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

@pytest.fixture
def mock_file(mock_transliteration_map):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_map))):
        yield

class TestSlugify:
    def test_basic_string(self, mock_file):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self, mock_file):
        assert slugify("") is None

    def test_punctuation_only(self, mock_file):
        assert slugify("!@#$%^&*()") is None

    def test_custom_separator(self, mock_file):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_mixed_case(self, mock_file):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self, mock_file):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self, mock_file):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_leading_trailing_whitespace(self, mock_file):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self, mock_file):
        assert slugify("foo    bar") == "foo-bar"

    def test_truncate_too_small(self, mock_file):
        assert slugify("Hello World", truncate=1) is None

    def test_non_string_input(self, mock_file):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator(self, mock_file):
        with pytest.raises(ValueError):
            slugify("Hello", separator="")

    def test_invalid_truncate(self, mock_file):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=0)

    def test_invalid_ignore_type(self, mock_file):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)

    def test_unicode_transliteration(self, mock_file):
        assert slugify("é") == "e"
        assert slugify("你") == "ni"
        assert slugify("好") == "hao"

    def test_unicode_normalization(self, mock_file):
        assert slugify("café") == "cafe"
        assert slugify("café", ignore=["é"]) == "café"

    def test_combining_marks(self, mock_file):
        assert slugify("café") == "cafe"
        assert slugify("café", ignore=["é"]) == "café"

    def test_empty_result_after_cleaning(self, mock_file):
        assert slugify("!!!") is None

    def test_truncate_with_ignored_characters(self, mock_file):
        assert slugify("你好，世界", truncate=5, ignore=["你"]) == "你-shi"

    def test_truncate_without_breaking_words(self, mock_file):
        assert slugify("Hello World", truncate=8) == "hello"

    def test_lowercase_disabled(self, mock_file):
        assert slugify("Hello World", lowercase=False) == "Hello-World"

    def test_leading_trailing_separators(self, mock_file):
        assert slugify("-Hello-World-") == "hello-world"

    def test_multiple_separators(self, mock_file):
        assert slugify("Hello--World") == "hello-world"

    def test_ignore_list(self, mock_file):
        assert slugify("Hello@World", ignore=["@"]) == "hello@world"

    def test_ignore_string(self, mock_file):
        assert slugify("Hello@World", ignore="@") == "hello@world"

    def test_ignore_multiple_characters(self, mock_file):
        assert slugify("Hello@World#", ignore=["@", "#"]) == "hello@world#"

    def test_truncate_with_ignored_characters_at_boundary(self, mock_file):
        assert slugify("Hello@World", truncate=6, ignore=["@"]) == "hello@"

    def test_truncate_with_ignored_characters_exceeding_boundary(self, mock_file):
        assert slugify("Hello@World", truncate=5, ignore=["@"]) == "hello"