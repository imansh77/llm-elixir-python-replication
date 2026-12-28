import pytest
from implementation import slugify

@pytest.fixture
def mock_transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file)
    return file_path

def test_slugify_basic(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_transliteration_data):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase(mock_transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_characters(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_data):
    assert slugify("") is None

def test_slugify_punctuation_only(mock_transliteration_data):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_transliteration_data):
    assert slugify("你好，世界") == "ni-hao-shi-jie"

def test_slugify_small_truncate(mock_transliteration_data):
    assert slugify("Hello World", truncate=1) == ""

def test_slugify_custom_separator(mock_transliteration_data):
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_ignore_multiple_characters(mock_transliteration_data):
    assert slugify("Hello@World", ignore=["@"]) == "hello@world"

def test_slugify_repeated_separators(mock_transliteration_data):
    assert slugify("Hello--World") == "hello-world"

def test_slugify_truncate_without_breaking_words(mock_transliteration_data):
    assert slugify("Hello World", truncate=8) == "hello"

def test_slugify_non_ascii_characters(mock_transliteration_data):
    assert slugify("Café") == "cafe"

def test_slugify_unicode_normalization(mock_transliteration_data):
    assert slugify("Café") == "cafe"

def test_slugify_no_valid_characters(mock_transliteration_data):
    assert slugify("!!!") is None

def test_slugify_ignore_list_as_string(mock_transliteration_data):
    assert slugify("Hello@World", ignore="@") == "hello@world"

def test_slugify_ignore_list_as_list(mock_transliteration_data):
    assert slugify("Hello@World", ignore=["@"]) == "hello@world"

def test_slugify_truncate_exact_length(mock_transliteration_data):
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_longer_than_slug(mock_transliteration_data):
    assert slugify("Hello World", truncate=20) == "hello-world"