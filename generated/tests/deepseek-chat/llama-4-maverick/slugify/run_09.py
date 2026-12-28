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
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file)
    return file_path

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_uppercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_mixed_language():
    assert slugify("你好，世界") == "ni-hao-shi-jie"

def test_slugify_truncate_small():
    assert slugify("Call me maybe", truncate=1) == ""

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["o", "d"]) == "hell-o-worl-d"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="o") == "hell-o-worl-d"

def test_slugify_no_transliteration_needed():
    assert slugify("hello-world") == "hello-world"

def test_slugify_truncate_exact_length():
    assert slugify("Call me maybe", truncate=11) == "call-me"

def test_slugify_truncate_longer_than_slug():
    assert slugify("Call me maybe", truncate=20) == "call-me-maybe"

def test_slugify_ignore_characters_in_separator():
    assert slugify("Hello, World!", separator="o", ignore="o") == "hell-o-worl-d"

def test_slugify_unicode_normalization():
    assert slugify("café") == "cafe"

def test_slugify_unicode_transliteration():
    assert slugify("你好") == "ni-hao"

def test_slugify_unicode_transliteration_with_ignore():
    assert slugify("你好", ignore="你") == "你-hao"

def test_slugify_unicode_transliteration_with_ignore_list():
    assert slugify("你好", ignore=["你", "好"]) == "你好"

def test_slugify_unicode_transliteration_with_ignore_and_truncate():
    assert slugify("你好，世界", ignore=["你", "好"], truncate=5) == "你好-shi"

def test_slugify_unicode_transliteration_with_ignore_and_truncate_small():
    assert slugify("你好，世界", ignore=["你", "好"], truncate=1) == "你好"

def test_slugify_unicode_transliteration_with_ignore_and_truncate_exact():
    assert slugify("你好，世界", ignore=["你", "好"], truncate=6) == "你好-shi"

def test_slugify_unicode_transliteration_with_ignore_and_truncate_longer():
    assert slugify("你好，世界", ignore=["你", "好"], truncate=10) == "你好-shi-jie"