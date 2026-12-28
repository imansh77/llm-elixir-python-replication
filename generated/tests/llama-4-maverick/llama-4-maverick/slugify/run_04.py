import pytest
import json
from implementation import slugify, load_transliteration_data

@pytest.fixture
def transliteration_data():
    return load_transliteration_data()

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
    assert slugify("Hello, World!", ignore=[","]) == "hello,-world"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None

def test_slugify_punctuation_only_input():
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace():
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(transliteration_data):
    assert slugify("你好") == "ni-hao"
    assert slugify("Hello 你好") == "hello-ni-hao"

def test_slugify_small_truncate():
    assert slugify("This is a test", truncate=1) is None
    assert slugify("This is a test", truncate=2) == "this"

def test_slugify_ignore_list():
    assert slugify("Hello, World!", ignore=["!", ","]) == "hello,-world!"

def test_slugify_ignore_string():
    assert slugify("Hello, World!", ignore="!") == "hello-world!"

def test_slugify_transliteration(transliteration_data):
    assert slugify("é") == "e"

def test_slugify_normalization():
    assert slugify("café") == "cafe"

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_truncate_type():
    with pytest.raises(TypeError):
        slugify("test", truncate="10")

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("test", ignore=123)

class TestSlugifyEdgeCases:
    def test_empty_string_with_ignore(self):
        assert slugify("", ignore=["a"]) is None

    def test_punctuation_with_ignore(self):
        assert slugify("!@#", ignore=["!"]) == "!"

    def test_whitespace_with_ignore(self):
        assert slugify("   ", ignore=[" "]) == " "

def test_load_transliteration_data():
    data = load_transliteration_data()
    assert isinstance(data, dict)
    assert all(isinstance(k, int) and isinstance(v, str) for k, v in data.items())

def test_slugify_data_file_not_found():
    import os
    import json
    original_open = open
    def mock_open(*args, **kwargs):
        if args[0] == 'slugify_data.json':
            raise FileNotFoundError
        return original_open(*args, **kwargs)
    with pytest.raises(FileNotFoundError):
        with pytest.MonkeyPatch.context() as mp:
            mp.setattr('builtins.open', mock_open)
            load_transliteration_data()

def test_slugify_data_file_invalid_json():
    import os
    import json
    original_open = open
    def mock_open(*args, **kwargs):
        if args[0] == 'slugify_data.json':
            class MockFile:
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    pass
                def read(self):
                    return "Invalid JSON"
            return MockFile()
        return original_open(*args, **kwargs)
    with pytest.raises(json.JSONDecodeError):
        with pytest.MonkeyPatch.context() as mp:
            mp.setattr('builtins.open', mock_open)
            load_transliteration_data()