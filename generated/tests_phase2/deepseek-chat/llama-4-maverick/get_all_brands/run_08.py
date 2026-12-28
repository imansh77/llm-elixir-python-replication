import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_empty_input_list(self):
        assert get_all_brands([]) == []

    def test_case_insensitivity_and_normalization(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
            {'brand': ' brandname '},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_whitespace_handling(self):
        products = [
            {'brand': '  brand 1  '},
            {'brand': 'brand 1'},
            {'brand': 'BRAND 1'},
        ]
        assert get_all_brands(products) == ['Brand 1']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product 1'},
            {'brand': 'Brand 1'},
            {'name': 'Product 2'},
        ]
        assert get_all_brands(products) == ['Brand 1']

    def test_all_empty_strings(self):
        products = [
            {'brand': ''},
            {'brand': ''},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_invalid(self):
        products = [
            {'brand': 'Valid Brand'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Another Brand'},
        ]
        assert sorted(get_all_brands(products)) == sorted(['Valid Brand', 'Another Brand'])