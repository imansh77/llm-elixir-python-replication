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
    def test_returns_unique_normalized_brands(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['BrandA', 'BrandB', 'BrandC']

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
        assert result == ['Apple']

    def test_brands_are_sorted_alphabetically(self):
        products = [
            {'brand': 'delta'},
            {'brand': 'Bravo'},
            {'brand': 'alpha'},
            {'brand': 'Charlie'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Bravo', 'Charlie', 'Delta']

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'brand!@#'},
            {'brand': ' BRAND!@# '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand!@#', 'Brand123']

    def test_brand_with_only_spaces_is_ignored(self):
        products = [
            {'brand': '   '},
            {'brand': '   \t\n'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_mixed_valid_and_invalid_entries(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': 'BRANDB'},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_brand_key_exists_but_value_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandB'}},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'BrandA'},
            {'brand': '  branda'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']