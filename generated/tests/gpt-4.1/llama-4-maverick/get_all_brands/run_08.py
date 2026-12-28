# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_valid_brands():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]

@pytest.fixture
def products_with_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {},
    ]

@pytest.fixture
def products_with_duplicates_and_blanks():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def products_with_mixed_cases_and_spaces():
    return [
        {'brand': 'apple'},
        {'brand': 'Apple'},
        {'brand': 'APPLE '},
        {'brand': '  apple'},
        {'brand': 'aPpLe'},
        {'brand': 'Samsung'},
        {'brand': 'SAMSUNG'},
        {'brand': 'samsung'},
        {'brand': '  SAMSUNG  '},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {},
        {'brand': 'Sony'},
        {'brand': None},
        {'brand': ''},
        {},
        {'brand': 'sony'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_normal_case(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert len(result) == 3

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        # Arrange
        products = products_with_invalid_brands

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_deduplicates_and_normalizes_brands(self, products_with_duplicates_and_blanks):
        # Arrange
        products = products_with_duplicates_and_blanks

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname'] or result == ['Brandname']  # Only one unique, normalized brand

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_case_insensitivity_and_whitespace(self, products_with_mixed_cases_and_spaces):
        # Arrange
        products = products_with_mixed_cases_and_spaces

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Apple', 'Samsung'}
        assert len(result) == 2

    def test_missing_brand_key(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Sony'}
        assert len(result) == 1

    def test_all_none_and_empty_strings(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brands_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  Nike  '},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': '  adidas'},
            {'brand': 'Adidas  '},
            {'brand': 'ADIDAS'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Nike', 'Adidas'}
        assert len(result) == 2

    def test_brands_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!'},
            {'brand': 'BRAND!'},
            {'brand': 'Brand#'},
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Brand123', 'Brand!', 'Brand#'}
        assert len(result) == 3

    def test_brands_with_mixed_valid_and_invalid(self):
        # Arrange
        products = [
            {'brand': 'Canon'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'canon'},
            {'brand': 'CANON'},
            {'brand': 'Nikon'},
            {'brand': 'nikon'},
            {'brand': ' '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert set(result) == {'Canon', 'Nikon'}
        assert len(result) == 2