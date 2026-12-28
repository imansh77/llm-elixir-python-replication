import pytest
from implementation import slugify

class TestSlugify:
    def test_basic_slugify(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_uppercase(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_empty_input(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_mixed_language(self):
        assert slugify("你好") == "ni-hao"

    def test_small_truncate(self):
        assert slugify("Hello World", truncate=1) == ""

    def test_ignore_multiple_characters(self):
        assert slugify("abc123!@#", ignore=["!", "@", "#"]) == "abc123!@#"

    def test_unicode_normalization(self):
        assert slugify("café") == "cafe"

    def test_non_ascii_characters(self):
        assert slugify("Café au lait") == "cafe-au-lait"

    def test_truncate_with_separator(self):
        assert slugify("foo-bar-baz", truncate=7) == "foo-bar"

    def test_ignore_list(self):
        assert slugify("foo!bar@baz", ignore=["!", "@"]) == "foo!bar@baz"

    def test_ignore_string(self):
        assert slugify("foo!bar@baz", ignore="!@") == "foo!bar@baz"

    def test_truncate_exact_length(self):
        assert slugify("foo-bar", truncate=7) == "foo-bar"

    def test_truncate_longer_than_slug(self):
        assert slugify("foo-bar", truncate=10) == "foo-bar"

    def test_truncate_zero(self):
        assert slugify("foo-bar", truncate=0) == ""

    def test_truncate_negative(self):
        assert slugify("foo-bar", truncate=-1) == ""

    def test_ignore_non_existent_characters(self):
        assert slugify("foo-bar", ignore=["x", "y", "z"]) == "foo-bar"

    def test_ignore_all_characters(self):
        assert slugify("foo-bar", ignore=["f", "o", "b", "a", "r", "-"]) == "foo-bar"

    def test_ignore_with_truncate(self):
        assert slugify("foo-bar-baz", ignore=["-"], truncate=7) == "foobar"

    def test_ignore_with_truncate_and_separator(self):
        assert slugify("foo-bar-baz", ignore=["-"], separator="_", truncate=7) == "foo_bar"