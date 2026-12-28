import pytest
from implementation import slugify

@pytest.fixture
def mock_translit_map(monkeypatch):
    mock_map = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    monkeypatch.setattr('implementation._TRANSLIT_MAP', mock_map)

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_translit_map):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_translit_map):
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate():
    assert slugify("Hello World", truncate=1) is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore=",!") == "hello,-world!"

def test_slugify_no_lowercase():
    assert slugify("Hello World", lowercase=False) == "Hello-World"

def test_slugify_truncate_exact_length():
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_partial_word():
    assert slugify("Hello World", truncate=7) == "hello"

def test_slugify_truncate_no_valid_words():
    assert slugify("Hello World", truncate=2) is None

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_unicode_transliteration(mock_translit_map):
    assert slugify("é") == "e"

def test_slugify_unicode_transliteration_ignored(mock_translit_map):
    assert slugify("é", ignore="é") == "é"

def test_slugify_multiple_separators():
    assert slugify("foo--bar") == "foo-bar"

def test_slugify_leading_separator():
    assert slugify("-foo") == "foo"

def test_slugify_trailing_separator():
    assert slugify("foo-") == "foo"

def test_slugify_leading_and_trailing_separator():
    assert slugify("-foo-") == "foo"

def test_slugify_custom_separator():
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_no_words_after_cleaning():
    assert slugify("!@#", ignore="") is None

def test_slugify_ignore_all_punctuation():
    assert slugify("Hello, World!", ignore=",!") == "hello,-world!"

def test_slugify_truncate_with_ignored_chars():
    assert slugify("Hello, World!", truncate=5, ignore=",") == "hello"