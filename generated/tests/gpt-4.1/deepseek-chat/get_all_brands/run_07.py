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
    ]

@pytest.fixture
def products_with_mixed_brands():
    return [
        {'brand': 'BrandX'},
        {'brand': 'brandx'},
        {'brand': ' BRANDX '},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BrandY'},
        {'brand': 'brandY'},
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
def products_with_varied_casing_and_spaces():
    return [
        {'brand': 'apple'},
        {'brand': 'Apple'},
        {'brand': 'APPLE'},
        {'brand': ' apple '},
        {'brand': 'aPpLe'},
        {'brand': '  '},
        {'brand': None},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_sorted(self, products_with_valid_brands):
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

    def test_returns_empty_list_for_empty_input(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_mixed_brands):
        # Arrange
        products = products_with_mixed_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx', 'Brandy']

    def test_ignores_missing_brand_key(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandz']

    def test_normalizes_varied_casing_and_spaces(self, products_with_varied_casing_and_spaces):
        # Arrange
        products = products_with_varied_casing_and_spaces
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Apple']

    def test_handles_all_none_and_empty_strings(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_handles_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': '  SONY  '},
            {'brand': 'Samsung'},
            {'brand': 'samsung'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Samsung', 'Sony']

    def test_handles_non_string_brand_values(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
            {'brand': ['list']},
            {'brand': {'dict': 'value'}},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand']

    def test_handles_multiple_duplicates_and_whitespace(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': ' NIKE '},
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': '  adidas  '},
            {'brand': ''},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Adidas', 'Nike']