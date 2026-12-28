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
            {'brand': None},
            {'brand': ''},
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
        # All should be capitalized and unique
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
        # Only one unique brand, normalized
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brands_with_whitespace_and_case(self):
        products = [
            {'brand': '  brandA  '},
            {'brand': 'BRANDA'},
            {'brand': 'Branda'},
            {'brand': '  '},
            {'brand': None},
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
            {'brand': 'BRANDC'},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        # Should return Branda, Brandb, Brandc
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_missing_brand_key_treated_as_empty(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandB'},
            {'brand': 'BRANDB'},
            {'brand': 'brandc'},
            {'brand': 'BRANDC'},
            {'brand': ' '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': 'BRAND NAME'},
            {'brand': 'Brand  Name'},
        ]
        # Title case will capitalize each word, but double spaces will be preserved
        result = get_all_brands(products)
        assert set(result) == {'Brand Name', 'Brand  Name'}
        assert len(result) == 2

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brand123', 'Brand!@#'}
        assert len(result) == 2

    def test_all_invalid_products(self):
        products = [
            {},
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_order_is_not_guaranteed(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'},
        ]
        result = get_all_brands(products)
        # The order is not specified, so compare as sets
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}