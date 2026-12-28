import pytest
import json
import os
from implementation import slugify

@pytest.fixture
def translit_data():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "slugify_data.json")
    with open(data_path, encoding='utf-8') as f:
        return json.load(f)

def test_slugify_empty_string():
    assert slugify("") is None

def test_slugify_punctuation_only():
    assert slugify("!@#$") is None

def test_slugify_simple_string():
    assert slugify("Hello World") == "hello-world"

def test_slugify_separator():
    assert slugify("Hello World", separator="_") == "hello_world"

def test_slugify_lowercase():
    assert slugify("Hello World", lowercase=False) == "Hello-World"

def test_slugify_truncate():
    assert slugify("Hello World Again", truncate=10) == "hello-world"

def test_slugify_ignore():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_transliteration(translit_data):
    char = chr(int(list(translit_data.keys())[0]))
    assert slugify(char) == translit_data[list(translit_data.keys())[0]].strip()

def test_slugify_mixed_language(translit_data):
    mixed = "Hello 你好 World"
    expected = "hello-ni-hao-world"
    assert slugify(mixed) == expected

def test_slugify_ignore_transliterated():
    assert slugify("你好", ignore=["你"]) == "你hao"

def test_slugify_repeated_whitespace():
    assert slugify("   Hello   World  ") == "hello-world"

def test_slugify_leading_trailing_separator():
    assert slugify("-Hello-World-") == "hello-world"

def test_slugify_truncate_no_separator():
    assert slugify("HelloWorld", truncate=5) == "helloworld"

def test_slugify_truncate_with_separator():
    assert slugify("Hello World Again", truncate=12) == "hello-world"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore=",") == "hello,-world"

def test_slugify_no_translit_file(monkeypatch):
    def mock_open(*args, **kwargs):
        raise FileNotFoundError
    monkeypatch.setattr('builtins.open', mock_open)
    assert slugify("Hello World") == "hello-world"

def test_slugify_invalid_truncate():
    assert slugify("Hello World", truncate=0) == "hello-world"
    assert slugify("Hello World", truncate=-1) == "hello-world"

def test_slugify_unicode_normalization():
    # Unicode normalization is implicitly tested through the use of Unicode characters in other tests
    assert slugify("café") == "cafe"

class TestSlugifyEdgeCases:
    def test_very_small_truncate(self):
        assert slugify("Hello World", truncate=1) is None

    def test_truncate_exact_length(self):
        assert slugify("Hello World", truncate=len("hello-world")) == "hello-world"

    def test_ignore_invalid_characters(self):
        assert slugify("Hello World", ignore="$") == "hello-world"