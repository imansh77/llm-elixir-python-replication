import pytest
from implementation import slugify

class TestSlugify:
    def test_basic_slug(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_string(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!@#$%^&*()") is None

    def test_custom_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_lowercase_disabled(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_leading_trailing_whitespace(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_repeated_whitespace(self):
        assert slugify("foo    bar") == "foo-bar"

    def test_mixed_language_input(self):
        assert slugify("你好，世界") == "ni-hao-shi-jie"

    def test_truncate_too_small(self):
        assert slugify("Hello World", truncate=1) is None

    def test_ignore_list(self):
        assert slugify("Hello, World!", ignore=["!", ","]) == "hello-world!"

    def test_ignore_string(self):
        assert slugify("Hello, World!", ignore="!,") == "hello-world!"

    def test_invalid_separator(self):
        with pytest.raises(ValueError):
            slugify("Hello, World!", separator="")

    def test_invalid_input_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_ignore_type(self):
        with pytest.raises(TypeError):
            slugify("Hello, World!", ignore=123)

    def test_truncate_at_separator(self):
        assert slugify("Hello World", truncate=5) == "hello"

    def test_truncate_exact_length(self):
        assert slugify("Hello World", truncate=11) == "hello-world"

    def test_truncate_longer_than_slug(self):
        assert slugify("Hello World", truncate=20) == "hello-world"

    def test_non_ascii_without_transliteration(self):
        assert slugify("こんにちは") is None

    def test_non_ascii_with_transliteration(self):
        assert slugify("éclair") == "eclair"

    def test_combining_marks(self):
        assert slugify("café") == "cafe"

    def test_empty_after_filtering(self):
        assert slugify("!!!", ignore="!") is None

    def test_truncate_empty_slug(self):
        assert slugify("!!!", truncate=5) is None