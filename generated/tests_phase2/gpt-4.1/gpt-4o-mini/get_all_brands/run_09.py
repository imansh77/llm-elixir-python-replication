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
        # Order is not specified, so sort for comparison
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
        # Should deduplicate and normalize
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': '  BRAND NAME  '}
        ]
        result = get_all_brands(products)
        # Only first letter is capitalized, rest are lower
        assert result == ['Brand name']

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'}
        ]
        result = get_all_brands(products)
        # Numbers and symbols are preserved, only first letter is capitalized
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None}
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_all_brands_are_duplicates(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'Branda'}
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': '  branda'},
            {'brand': 'BrandB'},
            {'brand': 'BRANDB  '},
            {'brand': 'brandc'},
            {'brand': 'BRANDC'},
            {'brand': '  '}
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_brand_is_zero_length_string(self):
        products = [{'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_is_whitespace_only(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_is_single_character(self):
        products = [
            {'brand': 'a'},
            {'brand': 'A'},
            {'brand': ' a '},
            {'brand': 'b'}
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['A', 'B']

    def test_brand_with_mixed_alphanumeric_and_symbols(self):
        products = [
            {'brand': 'brand-1'},
            {'brand': 'Brand-1'},
            {'brand': 'BRAND-2'},
            {'brand': 'brand-2'}
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brand-1', 'Brand-2']