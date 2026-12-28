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
            {'brand': 'Brandname'},
            {'brand': '  brandname  '},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_multiple_empty_and_none_values(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': 'Brandname'},
            {'brand': None},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_single_valid_brand(self):
        products = [
            {'brand': 'UniqueBrand'},
        ]
        expected = ['UniqueBrand']
        assert get_all_brands(products) == expected

    def test_all_brands_are_none(self):
        products = [
            {'brand': None},
            {'brand': None},
            {'brand': None},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_all_brands_are_empty_strings(self):
        products = [
            {'brand': ''},
            {'brand': ''},
            {'brand': ''},
        ]
        expected = []
        assert get_all_brands(products) == expected