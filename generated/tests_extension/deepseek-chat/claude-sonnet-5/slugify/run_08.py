import pytest
from implementation import slugify


class TestSlugify:
    def test_basic_slugify(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_empty_separator(self):
        assert slugify("Madam, I'm Adam", separator="") == "madamimadam"

    def test_preserve_case(self):
        assert slugify("StUdLy CaPs", lowercase=False) == "StUdLy-CaPs"

    def test_truncate(self):
        assert slugify("Call me maybe", truncate=10) == "call-me"

    def test_ignore_characters(self):
        assert slugify("你好，世界", ignore=["你", "好"]) == "你好-shi-jie"

    def test_whitespace_cleanup(self):
        assert slugify("  foo   bar  ") == "foo-bar"

    def test_empty_input(self):
        assert slugify("") is None

    def test_punctuation_only(self):
        assert slugify("!!!") is None

    def test_mixed_language_input(self):
        assert slugify("你好，World!") == "ni-hao-world"

    def test_truncate_too_small(self):
        assert slugify("Hello World", truncate=1) is None

    def test_invalid_string_type(self):
        with pytest.raises(TypeError):
            slugify(123)

    def test_invalid_separator_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", separator=123)

    def test_invalid_lowercase_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", lowercase=123)

    def test_invalid_truncate_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", truncate="ten")

    def test_negative_truncate(self):
        with pytest.raises(ValueError):
            slugify("Hello", truncate=-1)

    def test_ignore_option_as_string(self):
        assert slugify("Hello@World", ignore="@") == "hello@world"

    def test_ignore_option_as_list(self):
        assert slugify("Hello@World", ignore=["@", "!"]) == "hello@world"

    def test_ignore_option_invalid_type(self):
        with pytest.raises(TypeError):
            slugify("Hello", ignore=123)

    def test_transliteration(self):
        assert slugify("éclair") == "eclair"

    def test_transliteration_with_ignore(self):
        assert slugify("éclair", ignore=["é"]) == "éclair"

    def test_truncate_with_ignore(self):
        assert slugify("éclair", truncate=3, ignore=["é"]) == "écl"

    def test_truncate_with_ignore_and_separator(self):
        assert slugify("éclair croissant", truncate=10, ignore=["é"]) == "éclair-cro"

    def test_truncate_with_ignore_and_no_separator(self):
        assert slugify("éclaircroissant", truncate=10, ignore=["é"]) == "éclaircroi"