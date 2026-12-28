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
        {'brand': 'APPLE '},
        {'brand': '  apple'},
        {'brand': 'aPpLe'},
        {'brand': 'Samsung'},
        {'brand': 'SAMSUNG'},
        {'brand': 'samsung'},
        {'brand': '  SAMSUNG  '},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_sorted_and_capitalized(self, products_with_valid_brands):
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

    def test_deduplicates_and_normalizes_case_and_spaces(self, products_with_mixed_brands):
        products = products_with_mixed_brands
        result = get_all_brands(products)
        assert result == ['Brandx', 'Brandy']

    def test_ignores_missing_brand_key(self, products_with_missing_brand_key):
        products = products_with_missing_brand_key
        result = get_all_brands(products)
        assert result == ['Brandz']

    def test_handles_varied_casing_and_spaces(self, products_with_varied_casing_and_spaces):
        products = products_with_varied_casing_and_spaces
        result = get_all_brands(products)
        assert result == ['Apple', 'Samsung']

    def test_brand_with_only_spaces_is_ignored(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [{'brand': '  Lenovo  '}]
        result = get_all_brands(products)
        assert result == ['Lenovo']

    def test_multiple_duplicates_and_invalids(self):
        products = [
            {'brand': 'Sony'},
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': ''},
            {'brand': None},
            {'brand': '  sony  '},
            {'brand': 'Panasonic'},
            {'brand': 'PANASONIC'},
            {'brand': 'panasonic'},
        ]
        result = get_all_brands(products)
        assert result == ['Panasonic', 'Sony']

    def test_brand_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ['Brand']},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_all_brands_are_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
        ]
        result = get_all_brands(products)
        assert result == []