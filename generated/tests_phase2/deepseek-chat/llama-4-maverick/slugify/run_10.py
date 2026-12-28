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
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    monkeypatch.setattr('implementation.load_transliteration_data', lambda: data)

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
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate(mock_transliteration_data):
    assert slugify("Hello World", truncate=1) == ""

def test_slugify_ignore_multiple_characters(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["o", "l"]) == "hello-world"

def test_slugify_ignore_separator(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"]) == "hello-world"

def test_slugify_non_ascii_characters(mock_transliteration_data):
    assert slugify("Café") == "cafe"

def test_slugify_unicode_normalization(mock_transliteration_data):
    assert slugify("Café") == slugify("Cafe\u0301")

def test_slugify_truncate_exact_length(mock_transliteration_data):
    assert slugify("Hello World", truncate=11) == "hello-world"

def test_slugify_truncate_mid_word(mock_transliteration_data):
    assert slugify("Hello World", truncate=7) == "hello"

def test_slugify_truncate_no_separator(mock_transliteration_data):
    assert slugify("HelloWorld", truncate=5) == "hello"

def test_slugify_ignore_all_characters(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=list("Hello, World!")) == "Hello,-World!"

def test_slugify_ignore_separator_in_input(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"]) == "hello-world"

def test_slugify_ignore_non_existent_characters(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["x", "y", "z"]) == "hello-world"

def test_slugify_truncate_to_zero(mock_transliteration_data):
    assert slugify("Hello World", truncate=0) == ""

def test_slugify_truncate_longer_than_input(mock_transliteration_data):
    assert slugify("Hello World", truncate=20) == "hello-world"

def test_slugify_ignore_empty_list(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[]) == "hello-world"

def test_slugify_ignore_none(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=None) == "hello-world"

def test_slugify_ignore_string(mock_transliteration_data):
    assert slugify("Hello, World!", ignore="o") == "hello-world"

def test_slugify_ignore_list_with_separator(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"]) == "hello-world"

def test_slugify_ignore_list_with_multiple_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "o"]) == "hello-world"

def test_slugify_ignore_list_with_non_alphanumeric(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello-world"

def test_slugify_ignore_list_with_unicode(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_ignore_list_with_mixed_characters(mock_transliteration_data):
    assert slugify("Hello, 你好, World!", ignore=["o", "你"]) == "hello-你好-world"

def test_slugify_ignore_list_with_repeated_characters(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=["o", "o"]) == "hello-world"

def test_slugify_ignore_list_with_empty_string(mock_transliteration_data):
    assert slugify("Hello, World!", ignore=[""]) == "hello-world"

def test_slugify_ignore_list_with_space(mock_transliteration_data):
    assert slugify("Hello World", ignore=[" "]) == "hello world"

def test_slugify_ignore_list_with_separator_and_space(mock_transliteration_data):
    assert slugify("Hello World", ignore=[" ", "-"]) == "hello world"

def test_slugify_ignore_list_with_separator_and_other_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "o"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_non_alphanumeric(mock_transliteration_data):
    assert slugify("Hello-World!", ignore=["-", "!"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_unicode(mock_transliteration_data):
    assert slugify("你好-世界", ignore=["-", "你"]) == "你好-世界"

def test_slugify_ignore_list_with_separator_and_mixed_characters(mock_transliteration_data):
    assert slugify("Hello-你好-World", ignore=["-", "o", "你"]) == "hello-你好-world"

def test_slugify_ignore_list_with_separator_and_repeated_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_empty_string(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["", "-"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_space(mock_transliteration_data):
    assert slugify("Hello World", ignore=[" ", "-"]) == "hello world"

def test_slugify_ignore_list_with_separator_and_separator(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_non_existent_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "x", "y", "z"]) == "hello-world"

def test_slugify_ignore_list_with_separator_and_truncate(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_longer_than_input(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=20) == "hello-world"

def test_slugify_ignore_list_with_separator_and_truncate_to_zero(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=0) == ""

def test_slugify_ignore_list_with_separator_and_truncate_mid_word(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=7) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_exact_length(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=11) == "hello-world"

def test_slugify_ignore_list_with_separator_and_truncate_no_separator(mock_transliteration_data):
    assert slugify("HelloWorld", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_in_input(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_other_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "o"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_non_alphanumeric(mock_transliteration_data):
    assert slugify("Hello-World!", ignore=["-", "!"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_unicode(mock_transliteration_data):
    assert slugify("你好-世界", ignore=["-", "你"], truncate=5) == "你好"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_mixed_characters(mock_transliteration_data):
    assert slugify("Hello-你好-World", ignore=["-", "o", "你"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_repeated_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_empty_string(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_space(mock_transliteration_data):
    assert slugify("Hello World", ignore=[" ", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_separator(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_non_existent_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "x", "y", "z"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_longer_than_input(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=20) == "hello-world"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_to_zero(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=0) == ""

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_mid_word(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=7) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_exact_length(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=11) == "hello-world"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_no_separator(mock_transliteration_data):
    assert slugify("HelloWorld", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_in_input(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_other_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "o"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_non_alphanumeric(mock_transliteration_data):
    assert slugify("Hello-World!", ignore=["-", "!"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_unicode(mock_transliteration_data):
    assert slugify("你好-世界", ignore=["-", "你"], truncate=5) == "你好"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_mixed_characters(mock_transliteration_data):
    assert slugify("Hello-你好-World", ignore=["-", "o", "你"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_repeated_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_empty_string(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_space(mock_transliteration_data):
    assert slugify("Hello World", ignore=[" ", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_separator(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "-"], truncate=5) == "hello"

def test_slugify_ignore_list_with_separator_and_truncate_separator_and_truncate_separator_and_non_existent_characters(mock_transliteration_data):
    assert slugify("Hello-World", ignore=["-", "x", "y", "z"], truncate=5) == "hello"