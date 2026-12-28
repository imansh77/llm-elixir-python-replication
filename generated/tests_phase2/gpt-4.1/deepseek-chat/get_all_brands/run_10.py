# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_none_and_empty_brands_returns_empty_list(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_single_valid_brand(self):
        products = [{'brand': 'BrandX'}]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_multiple_unique_brands(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA '},
            {'brand': '  branda'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': '  '},
            {'brand': 'BrandA'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandB  '},
            {'brand': '  BrandC  '},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_brands_with_mixed_case_and_spaces(self):
        products = [
            {'brand': 'brandx'},
            {'brand': 'BRANDX'},
            {'brand': 'BrandX '},
            {'brand': '  bRaNdX'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_multiple_brands_with_duplicates_and_invalids(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': ''},
            {'brand': None},
            {'brand': 'BRANDB'},
            {'brand': 'BrandC'},
            {'brand': 'brandc'},
            {'brand': '  '},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': 'BRAND!@#'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_all_invalid_products(self):
        products = [
            {},
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_order_of_output_is_sorted(self):
        products = [
            {'brand': 'zeta'},
            {'brand': 'alpha'},
            {'brand': 'Beta'},
            {'brand': 'ALPHA'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta', 'Zeta']