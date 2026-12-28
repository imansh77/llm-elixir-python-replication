import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_valid_password(self):
        password = "Abcdefghij1!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        password = "A" + "a" * 69 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_only_complexity(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_only_complexity(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_allowed_punctuation_marks(self):
        for char in "!?@#$%^&*_":
            password = f"Abcdefghijk{char}"
            result = validate_password(password)
            assert result == ("ok", {"password": password}), f"Failed for char: {char}"

    def test_password_unmodified_on_success(self):
        password = "MySecure@Pass123"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password
        assert data["password"] is password


class TestValidatePasswordMissing:
    """Tests for missing/None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_message_exact(self):
        status, error_map = validate_password(None)
        assert status == "error"
        assert error_map == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length validation errors."""

    def test_password_too_short(self):
        result = validate_password("Short1!")
        status, error_map = result
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_password_empty_string(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_password_too_long(self):
        password = "A" * 73 + "a1!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_password_exactly_11_characters_fails(self):
        password = "Abcdefghij1"
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_password_exactly_73_characters_fails(self):
        password = "A" + "a" * 70 + "1!"
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_short_password_with_missing_complexity(self):
        status, error_map = validate_password("abc")
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity validation."""

    def test_missing_uppercase(self):
        status, error_map = validate_password("lowercase123!")
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_lowercase(self):
        status, error_map = validate_password("UPPERCASE123!")
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_digit_and_punctuation(self):
        status, error_map = validate_password("NoDigitsOrPunct")
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_weak_password_no_upper_no_digit_punct(self):
        result = validate_password("weakpassword")
        status, error_map = result
        assert status == "error"
        errors = error_map["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors
        assert "should be at least 12 character(s)" not in errors

    def test_all_uppercase_no_lower_no_digit_punct(self):
        status, error_map = validate_password("ALLUPPERCASE")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_only_letters_no_digit_or_punctuation(self):
        status, error_map = validate_password("OnlyLettersHere")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordMultipleErrors:
    """Tests for multiple simultaneous validation failures."""

    def test_multiple_errors_short_and_missing_complexity(self):
        status, error_map = validate_password("short")
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors_for_single_char(self):
        status, error_map = validate_password("a")
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_error_order_matches_specification(self):
        status, error_map = validate_password("weakpassword")
        assert status == "error"
        assert error_map == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_digits_only_missing_upper_and_lower(self):
        status, error_map = validate_password("123456789012")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors


class TestValidatePasswordTypeHandling:
    """Tests for handling of non-string inputs."""

    def test_integer_input_returns_error(self):
        status, error_map = validate_password(12345678901234)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_list_input_returns_error(self):
        status, error_map = validate_password(["password"])
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_dict_input_returns_error(self):
        status, error_map = validate_password({"pw": "value"})
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_boolean_input_returns_error(self):
        # bool is subclass of int in Python, not str, so should error
        status, error_map = validate_password(True)
        assert status == "error"
        assert "must be a string" in error_map["password"]


class TestValidatePasswordReturnStructure:
    """Tests to verify the overall shape/type of the returned tuple."""

    def test_success_return_is_tuple_of_len_2(self):
        result = validate_password("ValidPassword123!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple_of_len_2(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_first_element_is_ok_string(self):
        status, _ = validate_password("ValidPassword123!")
        assert status == "ok"

    def test_error_first_element_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_second_element_is_dict_with_password_key(self):
        _, data = validate_password("ValidPassword123!")
        assert isinstance(data, dict)
        assert "password" in data

    def test_error_second_element_is_dict_with_password_key(self):
        _, error_map = validate_password(None)
        assert isinstance(error_map, dict)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)

    def test_error_list_contains_only_strings(self):
        _, error_map = validate_password("short")
        for msg in error_map["password"]:
            assert isinstance(msg, str)


class TestValidatePasswordBoundaryConditions:
    """Additional boundary and edge case tests."""

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!ABC"
        result = validate_password(password)
        status, data = result
        # Should pass since it has upper, lower(unicode counts?), digit
        # re.search [a-z] wouldn't match unicode lower letters like ä unless ASCII only
        # We just check it doesn't crash and returns expected structure
        assert status in ("ok", "error")

    def test_password_with_only_special_characters_and_length(self):
        password = "!@#$%^&*_!@#"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_with_whitespace_only(self):
        password = " " * 12
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_leading_trailing_spaces_valid(self):
        password = " StrongP@ss1 "
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_exact_boundary_13_chars_valid(self):
        password = "Abcdefghij12!"
        assert len(password) == 13
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_with_non_ascii_punctuation_not_recognized(self):
        # Using a character not in the allowed punctuation set
        password = "Abcdefghijkl~"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]