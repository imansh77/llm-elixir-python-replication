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
            {'brand': None},
            {'brand': ''},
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
        assert result == ['Branda', 'Brandb', 'Brandc']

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
            {'brand': 'BrandA'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_brands_with_internal_spaces_are_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_brand_key_missing_in_some_products(self):
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'other_key': 'value'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_brand_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandA'}},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brands_are_sorted_alphabetically(self):
        products = [
            {'brand': 'zeta'},
            {'brand': 'alpha'},
            {'brand': 'Beta'},
            {'brand': 'gamma'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta', 'Gamma', 'Zeta']

    def test_example_from_specification_normal_case(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_example_from_specification_only_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_example_from_specification_mixed_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']