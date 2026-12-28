import json
import os
import pytest
from implementation import slugify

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
    assert slugify("very long string that needs truncation", truncate=15) == "very-long"

def test_slugify_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("foo!bar", ignore="!") == "foo!bar"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$") is None

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_invalid_separator():
    with pytest.raises(ValueError):
        slugify("foo", separator="")
    with pytest.raises(ValueError):
        slugify("foo", separator=123)

def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("foo", ignore=123)
    with pytest.raises(TypeError):
        slugify("foo", ignore={"key": "value"})

def test_slugify_truncate_invalid_value():
    with pytest.raises(ValueError):
        slugify("foo", truncate=0)
    with pytest.raises(ValueError):
        slugify("foo", truncate=-1)
    with pytest.raises(ValueError):
        slugify("foo", truncate="abc")

def test_slugify_transliteration():
    assert slugify("école") == "ecole"

def test_slugify_repeated_separators():
    assert slugify("foo  bar") == "foo-bar"
    assert slugify("foo---bar", separator="-") == "foo-bar"

def test_slugify_leading_trailing_separators():
    assert slugify("  foo bar  ") == "foo-bar"
    assert slugify("-foo-bar-", separator="-") == "foo-bar"

def test_slugify_unicode_normalization():
    # Test with a character that has different normalization forms
    assert slugify("\u0041\u0308") == "a"

def test_transliteration_map_loading():
    # Create a temporary transliteration map
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    original_data = None
    try:
        with open(data_file, encoding='utf-8') as f:
            original_data = json.load(f)
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump({"123": "abc"}, f)
        # Reload the module to test the new transliteration map
        from importlib import reload
        import implementation
        reload(implementation)
        from implementation import slugify
        assert slugify(chr(123)) == "abc"
    finally:
        # Restore the original transliteration map
        if original_data is not None:
            with open(data_file, 'w', encoding='utf-8') as f:
                json.dump(original_data, f)
        else:
            os.remove(data_file)
        # Reload the module again to restore the original transliteration map
        reload(implementation)

def test_transliteration_map_missing():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    original_data = None
    try:
        with open(data_file, encoding='utf-8') as f:
            original_data = json.load(f)
        os.remove(data_file)
        with pytest.raises(RuntimeError):
            from implementation import _load_transliteration_map
            _load_transliteration_map()
    finally:
        if original_data is not None:
            with open(data_file, 'w', encoding='utf-8') as f:
                json.dump(original_data, f)

def test_transliteration_map_invalid_json():
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    original_data = None
    try:
        with open(data_file, encoding='utf-8') as f:
            original_data = json.load(f)
        with open(data_file, 'w', encoding='utf-8') as f:
            f.write("Invalid JSON")
        with pytest.raises(RuntimeError):
            from implementation import _load_transliteration_map
            _load_transliteration_map()
    finally:
        if original_data is not None:
            with open(data_file, 'w', encoding='utf-8') as f:
                json.dump(original_data, f)