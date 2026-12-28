import pytest
from implementation import slugify

@pytest.fixture
def transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("Call me maybe", truncate=5) == "call"
    assert slugify("This is a test", truncate=2) == "this"

def test_slugify_ignore_characters():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Hello, World!", ignore=["!"]) == "hello-world!"

def test_slugify_edge_cases():
    assert slugify("") is None
    assert slugify("!!!") is None
    assert slugify("   ") is None
    assert slugify("   foo   bar  ") == "foo-bar"
    assert slugify("   foo   bar  ", separator="_") == "foo_bar"

def test_slugify_unicode(transliteration_data):
    assert slugify("你好", ignore=["你", "好"]) == "你好"
    assert slugify("你好，世界") == "ni-hao-shi-jie"
    assert slugify("你好，世界", separator="_") == "ni_hao_shi_jie"

def test_slugify_lowercase_option():
    assert slugify("Hello, World!", lowercase=True) == "hello-world"
    assert slugify("Hello, World!", lowercase=False) == "Hello-World"

def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"
    assert slugify("Hello World", separator=" ") == "hello world"

def test_slugify_multiple_spaces():
    assert slugify("This   is   a   test") == "this-is-a-test"
    assert slugify("This   is   a   test", separator="_") == "this_is_a_test"