import pytest
from implementation import slugify

@pytest.fixture
def mock_transliteration_data(tmp_path, monkeypatch):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file)
    monkeypatch.setattr("implementation.TRANSLITERATION_DATA", data)

def test_slugify_basic(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator(mock_transliteration_data):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase(mock_transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(mock_transliteration_data):
    assert slugify("") is None

def test_slugify_punctuation_only(mock_transliteration_data):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(mock_transliteration_data):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language(mock_transliteration_data):
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate(mock_transliteration_data):
    assert slugify("Hello World", truncate=1) == ""

def test_slugify_ignore_single_char(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_ignore_multiple_chars(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_non_string_input(mock_transliteration_data):
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_non_utf8_input(mock_transliteration_data):
    with pytest.raises(UnicodeDecodeError):
        slugify(b"\xff")

def test_slugify_truncate_exact_length(mock_transliteration_data):
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_longer_than_slug(mock_transliteration_data):
    assert slugify("Hello World", truncate=20) == "hello-world"

def test_slugify_truncate_between_words(mock_transliteration_data):
    assert slugify("Hello World", truncate=7) == "hello"

def test_slugify_truncate_at_separator(mock_transliteration_data):
    assert slugify("Hello World", truncate=5) == "hello"

def test_slugify_truncate_zero(mock_transliteration_data):
    assert slugify("Hello World", truncate=0) == ""

def test_slugify_truncate_negative(mock_transliteration_data):
    assert slugify("Hello World", truncate=-1) == "hello-world"

def test_slugify_ignore_empty_list(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[]) == "hello-world"

def test_slugify_ignore_none(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=None) == "hello-world"

def test_slugify_ignore_non_string(mock_transliteration_data):
    with pytest.raises(TypeError):
        slugify("Hello, World!", ignore=123)

def test_slugify_ignore_non_list_of_strings(mock_transliteration_data):
    with pytest.raises(TypeError):
        slugify("Hello, World!", ignore=[123])

def test_slugify_ignore_char_not_in_input(mock_transliteration_data):
    assert slugify("Hello World", ignore="!") == "hello-world"

def test_slugify_ignore_char_in_input(mock_transliteration_data):
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_ignore_char_in_middle(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_ignore_char_at_start(mock_transliteration_data):
    assert slugify("!Hello World", ignore="!") == "!hello-world"

def test_slugify_ignore_char_at_end(mock_transliteration_data):
    assert slugify("Hello World!", ignore="!") == "hello-world!"

def test_slugify_ignore_multiple_chars_in_input(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_multiple_chars_not_in_input(mock_transliteration_data):
    assert slugify("Hello World", ignore=[",", "!"]) == "hello-world"

def test_slugify_ignore_char_in_transliterated_string(mock_transliteration_data):
    assert slugify("你好", ignore="你") == "你-hao"

def test_slugify_ignore_char_in_transliterated_string_not_in_input(mock_transliteration_data):
    assert slugify("你好", ignore="!") == "ni-hao"

def test_slugify_ignore_char_in_transliterated_string_in_middle(mock_transliteration_data):
    assert slugify("你好，世界", ignore="你") == "你-shi-jie"

def test_slugify_ignore_char_in_transliterated_string_at_start(mock_transliteration_data):
    assert slugify("你好，世界", ignore="你") == "你-shi-jie"

def test_slugify_ignore_char_in_transliterated_string_at_end(mock_transliteration_data):
    assert slugify("你好，世界", ignore="界") == "ni-hao-界"

def test_slugify_ignore_multiple_chars_in_transliterated_string(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "界"]) == "你-shi-界"

def test_slugify_ignore_multiple_chars_in_transliterated_string_not_in_input(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["!", "@"]) == "ni-hao-shi-jie"

def test_slugify_ignore_multiple_chars_in_transliterated_string_in_middle(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_multiple_chars_in_transliterated_string_at_start(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_multiple_chars_in_transliterated_string_at_end(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["世", "界"]) == "ni-hao-世界"