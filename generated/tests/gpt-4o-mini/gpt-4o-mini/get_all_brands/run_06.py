# test_implementation.py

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
        assert get_all_brands(products) == expected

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

    def test_empty_product_list(self):
        products = []
        expected = []
        assert get_all_brands(products) == expected

    def test_case_insensitivity(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'brandname'},
            {'brand': '  '},
            {'brand': None},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_multiple_empty_strings(self):
        products = [
            {'brand': ''},
            {'brand': ''},
            {'brand': ''},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'ValidBrand'},
            {'brand': None},
            {'brand': ' '},
            {'brand': 'AnotherBrand'},
            {'brand': ''},
        ]
        expected = ['Validbrand', 'Anotherbrand']
        assert get_all_brands(products) == expected