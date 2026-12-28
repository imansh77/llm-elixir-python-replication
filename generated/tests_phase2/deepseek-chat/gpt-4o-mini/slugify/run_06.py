import json
import pytest
from unittest.mock import mock_open, patch
from implementation import slugify

# Fixture for mock transliteration data
@pytest.fixture
def mock_transliteration_data():
    return {
        "20320": "Ni ",
        "22909": "Hao ",
        "233": "e"
    }

def test_slugify_basic_ascii():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_with_truncate():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("a b c d e", truncate=3) == "a-b"
    assert slugify("abcde", truncate=1) == "a"

def test_slugify_with_ignore():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("a!b@c#", ignore=["@"]) == "abc"
    assert slugify("a!b@c#", ignore=["!", "@", "#"]) == "a!b@c"

def test_slugify_edge_cases():
    assert slugify("") is None
    assert slugify("  ") is None
    assert slugify("!@#$%") is None
    assert slugify("  foo   bar  ") == "foo-bar"

def test_slugify_custom_separator():
    assert slugify("a b c", separator="_") == "a_b_c"
    assert slugify("a  b  c", separator="") == "abc"

def test_slugify_mixed_unicode(mock_transliteration_data):
    with patch("builtins.open", mock_open(read_data=json.dumps(mock_transliteration_data))):
        assert slugify("é") == "e"
        assert slugify("你好") == "ni-hao"
        assert slugify("你好", ignore=["你"]) == "你-hao"

def test_slugify_preserves_ignored_chars():
    assert slugify("a*b*c", ignore=["*"]) == "a*b*c"
    assert slugify("a*b*c", ignore=["*"], separator="") == "a*b*c"

def test_slugify_truncate_with_ignored_chars():
    assert slugify("a*b*c", ignore=["*"], truncate=3) == "a*b"
    assert slugify("a*b*c", ignore=["*"], truncate=1) == "a"

def test_slugify_whitespace_handling():
    assert slugify("  leading") == "leading"
    assert slugify("trailing  ") == "trailing"
    assert slugify("  both  ") == "both"
    assert slugify("multi   space") == "multi-space"