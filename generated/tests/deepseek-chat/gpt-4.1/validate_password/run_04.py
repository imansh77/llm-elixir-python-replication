import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "password, expected",
    [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["can't be blank"]})),
    ],
)
def test_validate_password_empty_or_none(password, expected):
    assert validate_password(password) == expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("short", ("error", {"password": ["should be at least 12 character(s)"]})),
        (
            "a" * 73,
            ("error", {"password": ["should be at most 72 character(s)"]}),
        ),
    ],
)
def test_validate_password_length_errors(password, expected):
    assert validate_password(password) == expected


@pytest.mark.parametrize(
    "password, expected",
    [
        (
            "alllowercaseletters",
            (
                "error",
                {
                    "password": [
                        "at least one upper case character",
                        "at least one digit or punctuation character",
                    ]
                },
            ),
        ),
        (
            "ALLUPPERCASELETTERS",
            (
                "error",
                {
                    "password": [
                        "at least one lower case character",
                        "at least one digit or punctuation character",
                    ]
                },
            ),
        ),
        (
            "NoDigitsOrPunctuation",
            (
                "error",
                {"password": ["at least one digit or punctuation character"]},
            ),
        ),
    ],
)
def test_validate_password_complexity_errors(password, expected):
    assert validate_password(password) == expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("MixedCasePass12!", ("ok", {"password": "MixedCasePass12!"})),
        ("AnotherGoodP@ssw0rd", ("ok", {"password": "AnotherGoodP@ssw0rd"})),
    ],
)
def test_validate_password_valid(password, expected):
    assert validate_password(password) == expected


def test_validate_password_multiple_errors():
    password = "weak"
    result = validate_password(password)
    assert result[0] == "error"
    assert len(result[1]["password"]) == 3
    assert "should be at least 12 character(s)" in result[1]["password"]
    assert "at least one upper case character" in result[1]["password"]
    assert "at least one digit or punctuation character" in result[1]["password"]