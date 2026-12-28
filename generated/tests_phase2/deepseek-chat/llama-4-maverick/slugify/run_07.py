import json
import pytest
from implementation import slugify

@pytest.fixture
def mock_transliteration_data(tmp_path):
    data = {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e",
        "224": "a",
        "231": "c",
    }
    file_path = tmp_path / "slugify_data.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return file_path

def test_slugify_default_options(mock_transliteration_data):
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("你好，世界") == "ni-hao-shi-jie"
    assert slugify("Café au lait") == "cafe-au-lait"
    assert slugify("") is None
    assert slugify("!@#$%") is None

def test_slugify_custom_separator(mock_transliteration_data):
    assert slugify("Hello, World!", separator="_") == "hello_world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("foo bar baz", separator=".") == "foo.bar.baz"

def test_slugify_lowercase_option(mock_transliteration_data):
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"
    assert slugify("Élégant", lowercase=False) == "Elegant"

def test_slugify_truncate_option(mock_transliteration_data):
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("Short", truncate=100) == "short"
    assert slugify("a b c", truncate=1) == "a"

def test_slugify_ignore_option(mock_transliteration_data):
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Café & crème", ignore=["&"]) == "cafe-&-creme"
    assert slugify("a!b@c#", ignore=["@"]) == "ab@c"

def test_slugify_ignore_list_option(mock_transliteration_data):
    assert slugify("a!b@c#", ignore=["!", "#"]) == "a!b@c#"
    assert slugify("x y z", ignore=[" "]) == "x y z"

def test_slugify_mixed_options(mock_transliteration_data):
    assert (
        slugify("  Héllo  Wörld!  ", separator="_", lowercase=False, truncate=10)
        == "Hello_Worl"
    )
    assert (
        slugify("Special $tring", ignore=["$"], separator="+", lowercase=False)
        == "Special+$tring"
    )

def test_slugify_invalid_input():
    with pytest.raises(TypeError):
        slugify(123)
    with pytest.raises(TypeError):
        slugify(None)