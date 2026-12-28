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
        # Order is not specified, so sort for comparison
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrAnDa'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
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
        ]
        result = get_all_brands(products)
        # Both BrandA and BrandB should be present, deduped and capitalized
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': '  BRAND NAME  '},
        ]
        result = get_all_brands(products)
        # Only one unique, normalized brand
        assert result == ['Brand name']

    def test_brand_key_missing_in_some_products(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': 'BrandB'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_all_invalid_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_multiple_brands_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand1'},
            {'brand': 'brand1'},
            {'brand': 'Brand#2'},
            {'brand': 'BRAND#2'},
            {'brand': 'Brand_3'},
            {'brand': 'brand_3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brand#2', 'Brand1', 'Brand_3']

    def test_brand_with_mixed_case_and_trailing_spaces(self):
        products = [
            {'brand': 'bRaNdX '},
            {'brand': ' BRANDx'},
            {'brand': 'brandx'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_brand_with_only_spaces_is_ignored(self):
        products = [
            {'brand': '   '},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_no_brand_key_in_any_product(self):
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []

    def test_example_from_specification_normal_case(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_example_from_specification_only_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_example_from_specification_mixed_duplicates_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']