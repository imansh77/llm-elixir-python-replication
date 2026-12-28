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
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandA'},
        {'name': 'Product2'},
        {'brand': 'branda'},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'ValidBrand'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_in_capitalized_format(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert all(isinstance(b, str) for b in result)

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        # Arrange
        products = products_with_invalid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_deduplicates_and_normalizes_case_and_blanks(self, products_with_duplicates_and_blanks):
        # Arrange
        products = products_with_duplicates_and_blanks
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandname'] or set(result) == {'Brandname'}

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
        assert result == ['Apple'] or set(result) == {'Apple'}

    def test_missing_brand_key_treated_as_invalid(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda'}

    def test_ignores_non_string_brand_values(self, products_with_non_string_brand):
        # Arrange
        products = products_with_non_string_brand
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand'] or set(result) == {'Validbrand'}

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Sony '},
            {'brand': 'samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'Samsung'},
            {'brand': None},
            {'brand': ''},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Sony', 'Samsung'}

    def test_brand_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  Lenovo  '},
            {'brand': 'lenovo'},
            {'brand': 'LENOVO'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Lenovo'] or set(result) == {'Lenovo'}

    def test_brand_with_internal_spaces_preserved(self):
        # Arrange
        products = [
            {'brand': 'Hewlett Packard'},
            {'brand': 'hewlett packard'},
            {'brand': 'HEWLETT PACKARD'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Hewlett Packard'] or set(result) == {'Hewlett Packard'}

    def test_brand_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand#1'},
            {'brand': 'brand#1'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brand123', 'Brand#1'}