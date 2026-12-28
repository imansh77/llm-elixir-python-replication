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
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA '},
            {'brand': ' brandA'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brands_with_whitespace(self):
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'BrandB'},
            {'brand': '  brandb'},
            {'brand': 'BRANDC  '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': ' '},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_brand_key_missing(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brand_value_not_string(self):
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': 'BrandB'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Brandb']

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        products = [
            {'brand': 'BrandX'},
            {'brand': 'brandx'},
            {'brand': ' BRANDX '},
            {'brand': 'BrandY'},
            {'brand': 'BRANDY'},
            {'brand': 'brandz'},
            {'brand': 'BrandZ '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx', 'Brandy', 'Brandz']

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': 'BrandC'},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_internal_spaces(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
            {'brand': 'BrandName'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name', 'Brandname']

    def test_only_invalid_types(self):
        products = [
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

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