"""
Comprehensive pytest test cases for validate_password function.

Implementation under test is located in implementation.py in the
same directory as this test file.
"""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing / None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_only_password_key(self):
        _, result = validate_password(None)

        assert list(result.keys()) == ["password"]


class TestValidatePasswordType:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("bad_value", [123, 12.5, True, False, [], {}, ()])
    def test_non_string_password_returns_error(self, bad_value):
        status, result = validate_password(bad_value)

        assert status == "error"
        assert "password" in result
        assert isinstance(result["password"], list)
        assert len(result["password"]) >= 1


class TestValidatePasswordLength:
    """Tests for length constraints (12 to 72 characters)."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert any("character(s)" in msg for msg in result["password"])

    def test_password_exactly_11_characters_fails(self):
        password = "Aa1!Aa1!Aa1"  # 11 chars
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert any("character(s)" in msg for msg in result["password"])

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 chars, meets all complexity rules
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes_length_check(self):
        # Build a 72-character password satisfying all complexity rules
        password = "Aa1!" * 18  # 4 * 18 = 72 chars
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_characters_fails_length_check(self):
        password = "Aa1!" * 18 + "A"  # 73 chars
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert any("character(s)" in msg for msg in result["password"])

    def test_empty_string_password_fails_multiple_checks(self):
        status, result = validate_password("")

        assert status == "error"
        errors = result["password"]
        assert any("character(s)" in msg for msg in errors)
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_character(self):
        password = "STRONG@1234"  # 11 chars, no lowercase - will also fail length
        # Use a 12+ char version to isolate lowercase failure
        password = "STRONGP@1234"  # 12 chars, uppercase + digit/punct, no lowercase
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        password = "weakpassword1!"  # all lowercase + digit/punct, no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_character(self):
        password = "WeakPasswordOnly"  # letters only, no digit/punctuation

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
        password = "weakpassword"  # from spec example

        status, result = validate_password(password)

        assert status == "error"
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )[1]

    def test_missing_lowercase_and_uppercase(self):
        password = "1234567890!!"  # digits and punctuation only, 12 chars

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_all_complexity_checks_fail_for_short_lowercase_only(self):
        password = "aaaa"  # too short, lowercase only

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert any("character(s)" in msg for msg in errors)
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordSuccess:
    """Tests for valid passwords that should pass all checks."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ngPass!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "AnotherStr0ngPass!",
            "Valid1Password#",
            "Complex1Pass$word",
            "MyP4ssword_2024",
        ],
    )
    def test_various_valid_passwords_return_ok(self, password):
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_digit_no_punctuation_passes(self):
        password = "ValidPassw0rd"  # has digit satisfying the digit/punct rule

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_punctuation_no_digit_passes(self):
        password = "ValidPassword!"  # has punctuation satisfying the rule

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnTypeAndStructure:
    """Tests validating the general structure of return values."""

    def test_return_value_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"

    def test_error_map_values_are_lists_of_strings(self):
        _, result = validate_password("weak")

        assert isinstance(result, dict)
        for key, value in result.items():
            assert isinstance(key, str)
            assert isinstance(value, list)
            for msg in value:
                assert isinstance(msg, str)

    def test_success_result_is_dict_with_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, dict)
        assert "password" in result
        assert result["password"] == "StrongP@ssw0rd!"


class TestValidatePasswordEdgeCases:
    """Additional edge cases for boundary and special characters."""

    def test_password_with_special_characters_from_allowed_set(self):
        for char in "!?@#$%^&*_":
            password = f"Aa{char}bcdefghij"  # ensure length >= 12
            if len(password) < 12:
                password += "x" * (12 - len(password))

            status, result = validate_password(password)

            assert status == "ok", f"Failed for character: {char}"

    def test_password_with_digit_satisfies_complexity(self):
        password = "Aa1bcdefghij"
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_with_whitespace_only_fails_complexity(self):
        password = " " * 12  # 12 spaces, no letters/digits/punctuation

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"  # includes non-ascii chars but has required sets
        status, result = validate_password(password)

        # Should still pass since it has upper, lower, digit
        assert status == "ok"

    def test_very_long_password_exceeding_max_length(self):
        password = "A" * 100 + "a1!"

        status, result = validate_password(password)

        assert status == "error"
        assert any("character(s)" in msg for msg in result["password"])

    def test_password_with_multiple_spaces_and_valid_chars(self):
        password = "Valid Pass 1!"  # 13 chars including spaces
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"