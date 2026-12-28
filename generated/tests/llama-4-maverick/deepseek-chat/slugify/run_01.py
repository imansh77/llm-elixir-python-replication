import json
import pytest
from pathlib import Path
from implementation import slugify

@pytest.fixture
def translit_data(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    original_path = Path("slugify_data.json")
    if original_path.exists():
        original_path.rename(original_path.with_suffix(".bak"))
    file_path.rename("slugify_data.json")
    yield
    if Path("slugify_data.json.bak").exists():
        Path("slugify_data.json.bak").rename("slugify_data.json")

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$%^&*()") is None

def test_slugify_default_separator():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_custom_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase_false():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_transliteration(translit_data):
    assert slugify("你好") == "ni-hao"

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(translit_data):
    assert slugify("Hello 你好 World") == "hello-ni-hao-world"

def test_slugify_truncate_small_value():
    assert slugify("Call me maybe", truncate=2) is None

def test_slugify_truncate_exact_length():
    assert slugify("foo bar", truncate=7) == "foo-bar"

def test_slugify_ignore_multiple_chars():
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_ignore_non_ascii_chars(translit_data):
    assert slugify("你好，世界", ignore="你好") == "你好-shi-jie"

def test_slugify_invalid_utf8():
    with pytest.raises(UnicodeError):
        slugify("invalid utf-8 \udcff")

def test_slugify_no_translit_data(tmp_path):
    original_path = Path("slugify_data.json")
    if original_path.exists():
        original_path.rename(original_path.with_suffix(".bak"))
    assert slugify("你好") == "你好"

def test_slugify_separator_in_input():
    assert slugify("foo-bar", separator="-") == "foo-bar"

def test_slugify_consecutive_separators():
    assert slugify("foo  -  bar") == "foo-bar"

def test_slugify_trailing_separator():
    assert slugify("foo bar-") == "foo-bar"

def test_slugify_ignore_separator():
    assert slugify("foo-bar", ignore="-") == "foo-bar"

def test_slugify_empty_ignore():
    assert slugify("Hello, World!", ignore="") == "hello-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_truncate_zero():
    assert slugify("Call me maybe", truncate=0) == "call-me-maybe"

def test_slugify_truncate_negative():
    assert slugify("Call me maybe", truncate=-1) == "call-me-maybe"