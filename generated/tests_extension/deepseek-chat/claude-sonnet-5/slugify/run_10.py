import pytest
from implementation import slugify
from unittest.mock import mock_open, patch


# Fixtures
@pytest.fixture
def mock_slugify_data():
    """Fixture providing mock transliteration data."""
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }


# Helper functions
def create_mock_file(data):
    """Helper to create a mock file with given JSON data."""
    return mock_open(read_data=json.dumps(data))


# Tests
class TestSlugify:
    """Tests for the slugify function."""

    def test_basic_english(self):
        """Test basic English string conversion."""
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_separator(self):
        """Test with empty separator."""
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self):
        """Test preserving uppercase letters."""
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        """Test truncation without breaking words."""
        assert slugify("Call me maybe", truncate=10) == "call-me"
        assert slugify("Call me maybe", truncate=3) == "call"

    def test_empty_input(self):
        """Test empty input returns None."""
        assert slugify("") is None

    def test_punctuation_only(self):
        """Test input with only punctuation returns None."""
        assert slugify("!!!") is None

    def test_whitespace_handling(self):
        """Test whitespace normalization."""
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_ignore_chars(self):
        """Test preserving ignored characters."""
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
        assert slugify("a*b*c", ignore="*") == "a*b*c"

    def test_ignore_list(self):
        """Test preserving ignored characters from a list."""
        assert slugify("a*b*c", ignore=["*", "b"]) == "a*b*c"

    def test_invalid_string_type(self):
        """Test non-string input raises TypeError."""
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_ignore_type(self):
        """Test invalid ignore type raises TypeError."""
        with pytest.raises(TypeError):
            slugify("test", ignore=123)

    @patch('builtins.open', new_callable=mock_open, read_data='{"233": "e"}')
    def test_transliteration(self, mock_file):
        """Test Unicode transliteration."""
        assert slugify("é") == "e"

    @patch('builtins.open', side_effect=FileNotFoundError)
    def test_missing_transliteration_file(self, mock_file):
        """Test graceful handling of missing transliteration file."""
        assert slugify("é") == "e"  # Falls back to normalization

    def test_mixed_language(self, mock_slugify_data):
        """Test mixed language input with mock data."""
        with patch('implementation._load_transliteration_data', return_value=mock_slugify_data):
            assert slugify("你好") == "ni-hao"

    def test_very_small_truncate(self):
        """Test very small truncate values."""
        assert slugify("hello world", truncate=1) is None
        assert slugify("hello world", truncate=2) == "he"

    def test_preserve_case_with_ignore(self):
        """Test preserving case while also preserving ignored chars."""
        assert slugify("A*B*C", lowercase=False, ignore="*") == "A*B*C"

    def test_complex_ignore(self):
        """Test complex ignore patterns."""
        assert slugify("a@b#c", ignore=["@", "#"]) == "a@b#c"

    def test_edge_case_separator(self):
        """Test non-standard separator characters."""
        assert slugify("a b c", separator="_") == "a_b_c"
        assert slugify("a b c", separator="...") == "a...b...c"

    def test_all_ignored_chars(self):
        """Test when all characters are ignored."""
        assert slugify("***", ignore="*") == "***"