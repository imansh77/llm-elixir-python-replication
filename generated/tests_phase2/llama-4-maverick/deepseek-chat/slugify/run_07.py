import json
import pytest
from implementation import slugify
from pathlib import Path

@pytest.fixture
def translit_data_file(tmp_path):
    data = {"20320": "Ni ", "22909": "Hao ", "233": "e"}
    file_path = tmp_path / 'slugify_data.json'
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    original_dir = Path(__file__).parent
    original_file = original_dir / 'slugify_data.json'
    if original_file.exists():
        original_file.rename(original_file.with_suffix('.bak'))
    file_path.rename(original_dir / 'slugify_data.json')
    yield
    if original_file.with_suffix('.bak').exists():
        original_file.with_suffix('.bak').rename(original_file)

def test_slugify_default(translit_data_file):
    assert slugify("Hello, World!") == "hello-world"

def test_slugify_separator(translit_data_file):
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

def test_slugify_lowercase(translit_data_file):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncate(translit_data_file):
    assert slugify("Call me maybe", truncate=10) == "call-me"

def test_slugify_ignore(translit_data_file):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

def test_slugify_empty_input(translit_data_file):
    assert slugify("") is None
    assert slugify("   ") is None

def test_slugify_punctuation_only_input(translit_data_file):
    assert slugify("!@#$%^&*()") is None

def test_slugify_leading_trailing_whitespace(translit_data_file):
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_repeated_whitespace(translit_data_file):
    assert slugify("foo   bar") == "foo-bar"

def test_slugify_mixed_language_input(translit_data_file):
    assert slugify("你好") == "ni-hao"

def test_slugify_small_truncate_value(translit_data_file):
    assert slugify("Call me maybe", truncate=1) == ""

def test_slugify_invalid_input_type():
    with pytest.raises(TypeError):
        slugify(123)

def test_slugify_ignore_list(translit_data_file):
    assert slugify("Hello, World!", ignore=["H", "W"]) == "Hello-World"

def test_slugify_transliteration(translit_data_file):
    assert slugify("é") == "e"

def test_slugify_no_translit_data_file():
    original_dir = Path(__file__).parent
    original_file = original_dir / 'slugify_data.json'
    if original_file.exists():
        original_file.rename(original_file.with_suffix('.bak'))
    assert slugify("é") == "e"

def test_slugify_unicode_normalization(translit_data_file):
    assert slugify("\u00e9") == "e"

def test_slugify_cleanup(translit_data_file):
    assert slugify("---foo---bar---", separator="-") == "foo-bar"

def test_slugify_truncate_edge_case(translit_data_file):
    assert slugify("a b c", truncate=3, separator=' ') == "a b"

def test_slugify_ignore_punctuation(translit_data_file):
    assert slugify("Hello, World!", ignore=[",", "!"]) == "hello,-world!"