import json
import os
import pytest
from implementation import slugify

@pytest.fixture
def setup_transliteration_data(tmp_path):
    """Fixture to create a temporary slugify_data.json file for testing."""
    data = {
        "20320": "Ni ",  # 你
        "22909": "Hao ",  # 好
        "233": "e",      # é
        "252": "u"       # ü
    }
    data_path = tmp_path / "slugify_data.json"
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return str(data_path)

def test_slugify_basic_conversion():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("Madam, I'm Adam", separator="") == "madamimadam"
    assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

def test_slugify_empty_input():
    assert slugify("") is None
    assert slugify("   ") is None
    assert slugify("!@#$%") is None

def test_slugify_whitespace_handling():
    assert slugify("  foo   bar  ") == "foo-bar"
    assert slugify("leading and trailing  ", separator="_") == "leading_and_trailing"

def test_slugify_truncation():
    assert slugify("Call me maybe", truncate=10) == "call-me"
    assert slugify("This is a long string", truncate=5) == "this"
    assert slugify("short", truncate=10) == "short"

def test_slugify_ignore_chars():
    assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"
    assert slugify("Déjà vu", ignore=["é"]) == "deja-vu"
    assert slugify("a!b?c", ignore="!") == "a!b-c"

def test_slugify_transliteration(setup_transliteration_data, monkeypatch):
    monkeypatch.chdir(os.path.dirname(setup_transliteration_data))
    assert slugify("你好") == "ni-hao"
    assert slugify("déjà") == "deja"
    assert slugify("über", lowercase=False) == "Uber"

def test_slugify_no_transliteration_file(monkeypatch):
    monkeypatch.setattr("os.path.exists", lambda x: False)
    assert slugify("你好") == ""
    assert slugify("déjà") == "dj"

def test_slugify_mixed_input():
    assert slugify("Hello 你好") == "hello-ni-hao"
    assert slugify("Crème brûlée") == "creme-brulee"

def test_slugify_edge_cases():
    assert slugify("a") == "a"
    assert slugify("A", lowercase=False) == "A"
    assert slugify("a-b", separator="") == "ab"
    assert slugify("a b", separator="") == "ab"

def test_slugify_invalid_truncate():
    assert slugify("hello world", truncate=0) is None
    assert slugify("hello world", truncate=1) == "h"
    assert slugify("hello world", truncate=2) == "he"

def test_slugify_ignore_list_vs_str():
    assert slugify("a!b?c", ignore=["!", "?"]) == "a!b?c"
    assert slugify("a!b?c", ignore="!?") == "a!b?c"