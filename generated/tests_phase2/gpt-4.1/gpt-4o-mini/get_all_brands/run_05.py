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
            {'brand': None}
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
            {'brand': 'BrandC'}
        ]
        result = get_all_brands(products)
        # All should be capitalized and unique
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrAnDa'}
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '}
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
            {'brand': 'brandb'},
            {'brand': 'BRANDA'}
        ]
        result = get_all_brands(products)
        # Only 'Branda' and 'Brandb' should appear, deduplicated and capitalized
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brand_key_missing_in_some_products(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': 'BrandB'}
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'}
        ]
        result = get_all_brands(products)
        # Numbers and symbols should be preserved, deduplication is case-insensitive
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_all_brands_are_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
            {'brand': None}
        ]
        result = get_all_brands(products)
        assert result == []

    def test_order_is_not_guaranteed(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'}
        ]
        result = get_all_brands(products)
        # The order is not specified, but all brands must be present and unique
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_brand_with_mixed_case_and_spaces(self):
        products = [
            {'brand': '  bRaNdX  '},
            {'brand': 'BRANDx'},
            {'brand': 'brandx'}
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_multiple_products_with_same_brand_and_invalids(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': 'branda'},
            {'brand': ''},
            {'brand': 'BRANDA'},
            {'brand': '  '},
            {'brand': 'BrandB'}
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']