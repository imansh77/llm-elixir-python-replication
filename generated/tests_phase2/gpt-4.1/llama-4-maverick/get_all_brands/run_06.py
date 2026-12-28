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
            {'brand': ''},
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
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrAnDa'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brands_with_whitespace_and_case(self):
        products = [
            {'brand': '  brandA  '},
            {'brand': 'BRANDA'},
            {'brand': 'Branda '},
            {'brand': '  BrAnDa'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': 'brandb'},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_missing_brand_key_treated_as_empty(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brand_with_only_spaces_is_ignored(self):
        products = [
            {'brand': '   '},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_multiple_products_same_brand_varied_formatting(self):
        products = [
            {'brand': 'brandx'},
            {'brand': 'BrandX'},
            {'brand': 'BRANDX'},
            {'brand': '  brandx  '},
            {'brand': 'BrAnDx'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx'] or set(result) == {'Brandx'}

    def test_output_is_list_of_strings(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'},
        ]
        result = get_all_brands(products)
        assert isinstance(result, list)
        assert all(isinstance(b, str) for b in result)

    def test_output_is_empty_when_no_valid_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': 'BRAND NAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand Name'] or set(result) == {'Brand Name'}

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}