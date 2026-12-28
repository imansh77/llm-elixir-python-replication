# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    def test_empty_product_list_returns_empty(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_none_and_empty_brands_returns_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_single_valid_brand(self):
        products = [
            {'brand': 'BrandX'},
        ]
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
            {'brand': '  '},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb'}

    def test_missing_brand_key(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'other_key': 'value'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb'}

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand Name'] or set(result) == {'Brand Name'}

    def test_multiple_brands_with_similar_names(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandA '},
            {'brand': 'brandb'},
            {'brand': 'BrandC'},
            {'brand': 'BRANDC'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': 'BRAND!@#'},
        ]
        assert set(get_all_brands(products)) == {'Brand123', 'Brand!@#'}

    def test_brand_with_only_spaces(self):
        products = [
            {'brand': '   '},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_no_brand_key_in_any_product(self):
        products = [
            {},
            {'other': 'value'},
            {'another': 123},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_mixed_case_and_spaces(self):
        products = [
            {'brand': '  bRaNdX  '},
            {'brand': 'BRANDX'},
            {'brand': 'brandx'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx'] or set(result) == {'Brandx'}