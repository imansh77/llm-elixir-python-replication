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
        products = products_with_invalid_brands
        result = get_all_brands(products)
        assert result == []

    def test_returns_empty_list_for_empty_input(self):
        products = []
        result = get_all_brands(products)
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_mixed_brands):
        products = products_with_mixed_brands
        result = get_all_brands(products)
        assert result == ['Brandx', 'Brandy']

    def test_ignores_missing_brand_key(self, products_with_missing_brand_key):
        products = products_with_missing_brand_key
        result = get_all_brands(products)
        assert result == ['Brandz']

    def test_normalizes_casing_and_strips_spaces(self, products_with_varied_casing_and_spaces):
        products = products_with_varied_casing_and_spaces
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_handles_all_none_and_empty_strings(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_handles_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': '  SONY  '},
            {'brand': 'Samsung'},
            {'brand': 'samsung'},
            {'brand': '  '},
        ]
        result = get_all_brands(products)
        assert result == ['Samsung', 'Sony']

    def test_handles_single_valid_brand(self):
        products = [
            {'brand': 'Canon'},
        ]
        result = get_all_brands(products)
        assert result == ['Canon']

    def test_handles_multiple_brands_with_leading_trailing_spaces(self):
        products = [
            {'brand': '  LG'},
            {'brand': 'lg  '},
            {'brand': '  lg  '},
            {'brand': 'Panasonic'},
            {'brand': '  panasonic '},
        ]
        result = get_all_brands(products)
        assert result == ['Lg', 'Panasonic']

    def test_handles_brands_with_internal_spaces(self):
        products = [
            {'brand': 'Procter & Gamble'},
            {'brand': 'procter & gamble'},
            {'brand': '  Procter & Gamble  '},
            {'brand': 'Unilever'},
            {'brand': 'unilever'},
        ]
        result = get_all_brands(products)
        assert result == ['Procter & gamble', 'Unilever']