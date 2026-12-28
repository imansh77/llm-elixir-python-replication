import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    
    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        expected = ['Brandname1', 'Brandname2', 'Brandname3']
        assert sorted(get_all_brands(products)) == sorted(expected)

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_case_insensitivity(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_empty_product_list(self):
        products = []
        expected = []
        assert get_all_brands(products) == expected

    def test_all_brands_are_none_or_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': None},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'brandname'},
            {'brand': '  BRANDNAME  '},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_single_valid_brand(self):
        products = [
            {'brand': 'UniqueBrand'},
        ]
        expected = ['UniqueBrand']
        assert get_all_brands(products) == expected

    def test_multiple_brands_with_varied_cases(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BrandB'},
            {'brand': 'brandb'},
            {'brand': 'BrandC'},
        ]
        expected = ['Branda', 'Brandb', 'Brandc']
        assert sorted(get_all_brands(products)) == sorted(expected)