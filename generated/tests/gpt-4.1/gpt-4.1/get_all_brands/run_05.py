# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_valid_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
    ]

@pytest.fixture
def products_with_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {'brand': None},
    ]

@pytest.fixture
def products_with_duplicates_and_mixed_case():
    return [
        {'brand': 'BrandX'},
        {'brand': 'brandx'},
        {'brand': ' BRANDX '},
        {'brand': 'BrAnDx'},
        {'brand': 'BrandY'},
        {'brand': 'brandY'},
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandZ'},
        {},
        {'brand': None},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': ['BrandList']},
        {'brand': {'name': 'BrandDict'}},
        {'brand': 'BrandValid'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_in_capitalized_format(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        # Arrange
        products = products_with_invalid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_deduplicates_case_insensitively_and_strips_whitespace(self, products_with_duplicates_and_mixed_case):
        # Arrange
        products = products_with_duplicates_and_mixed_case
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx', 'Brandy']

    def test_returns_empty_list_for_empty_input(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_ignores_missing_brand_key(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandz']

    def test_ignores_non_string_brand_values(self, products_with_non_string_brand):
        # Arrange
        products = products_with_non_string_brand
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandvalid']

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'branda'},
            {'brand': 'BrandB'},
            {'brand': 'BRANDa'},
            {'brand': 'BrandB '},
            {'brand': ' '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb']

    def test_brand_with_leading_and_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  brandx  '},
            {'brand': '\tBrandX\n'},
            {'brand': 'BrandX'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx']

    def test_brand_with_internal_whitespace_preserved(self):
        # Arrange
        products = [
            {'brand': 'Brand X'},
            {'brand': ' brand x '},
            {'brand': 'BRAND X'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand x']

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE '},
            {'brand': 'samsung'},
            {'brand': 'Samsung'},
            {'brand': ' SAMSUNG'},
            {'brand': 'google'},
            {'brand': 'Google'},
            {'brand': 'GOOGLE'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Apple', 'Samsung', 'Google']

    def test_brand_with_only_whitespace(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '\t\n'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brand_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': 'brand!@#'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand123', 'Brand!@#']