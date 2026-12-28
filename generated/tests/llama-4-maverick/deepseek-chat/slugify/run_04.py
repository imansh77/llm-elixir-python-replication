import json
import pytest
from pathlib import Path
from implementation import slugify

@pytest.fixture
def trans_map_file(tmp_path):
    trans_map_data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }
    trans_map_path = tmp_path / 'slugify_data.json'
    with trans_map_path.open('w', encoding='utf-8') as f:
        json.dump(trans_map_data, f)
    original_cwd = Path.cwd()
    try:
        Path.chdir(tmp_path)
        yield
    finally:
        Path.chdir(original_cwd)

def test_slugify_default():
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar", separator="_") == "foo_bar"

def test_slugify_lowercase():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("StUdLy CaPs") == "studly-caps"

def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a test", truncate=5) == "this"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_empty_input():
    assert slugify("") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(trans_map_file):
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate():
    assert slugify("This is a test", truncate=1) is None

def test_slugify_transliteration(trans_map_file):
    assert slugify("é") == "e"

def test_slugify_invalid_trans_map_file(tmp_path):
    original_cwd = Path.cwd()
    try:
        Path.chdir(tmp_path)
        with open('slugify_data.json', 'w') as f:
            f.write('Invalid JSON')
        assert slugify("Hello") == "hello"
    finally:
        Path.chdir(original_cwd)

def test_slugify_missing_trans_map_file():
    original_cwd = Path.cwd()
    try:
        Path.chdir(Path(__file__).parent)
        assert slugify("Hello") == "hello"
    finally:
        Path.chdir(original_cwd)

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"

def test_slugify_ignore_none():
    assert slugify("Hello, World!") == "hello-world"