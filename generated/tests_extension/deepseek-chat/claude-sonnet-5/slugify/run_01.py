import pytest
from implementation import slugify


@pytest.fixture
def mock_transliteration_map(monkeypatch):
    def mock_load_transliteration_map():
        return {20320: "Ni ", 22909: "Hao ", 233: "e"}

    monkeypatch.setattr(
        "implementation._load_transliteration_map", mock_load_transliteration_map
    )


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty_separator():
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"


def test_slugify_preserve_case():
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"


def test_slugify_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"


def test_slugify_ignore_characters(mock_transliteration_map):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"


def test_slugify_whitespace():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_slugify_punctuation_only():
    assert slugify("!!!") is None


def test_slugify_empty_string():
    assert slugify("") is None


def test_slugify_truncate_too_small():
    assert slugify("Hello World", truncate=1) is None


def test_slugify_invalid_string_type():
    with pytest.raises(TypeError):
        slugify(123)


def test_slugify_invalid_truncate_type():
    with pytest.raises(ValueError):
        slugify("Hello World", truncate="invalid")


def test_slugify_invalid_truncate_value():
    with pytest.raises(ValueError):
        slugify("Hello World", truncate=-1)


def test_slugify_invalid_ignore_type():
    with pytest.raises(TypeError):
        slugify("Hello World", ignore=123)


def test_slugify_invalid_ignore_item_type():
    with pytest.raises(TypeError):
        slugify("Hello World", ignore=[123])


def test_slugify_mixed_language(mock_transliteration_map):
    assert slugify("你好éHello") == "ni-hao-e-hello"


def test_slugify_ignore_multiple_characters():
    assert slugify("Hello-World", ignore=["-", "H"]) == "Hello-World"


def test_slugify_truncate_at_word_boundary():
    assert slugify("Hello World", truncate=8) == "hello"


def test_slugify_truncate_exact_length():
    assert slugify("Hello World", truncate=11) == "hello-world"


def test_slugify_truncate_longer_than_slug():
    assert slugify("Hello World", truncate=20) == "hello-world"


def test_slugify_preserve_case_with_ignore():
    assert slugify("StUdLy CaPs", lowercase=False, ignore=["S"]) == "StUdLy-CaPs"


def test_slugify_ignore_all_characters():
    assert slugify("Hello World", ignore="Hello World") == "Hello-World"