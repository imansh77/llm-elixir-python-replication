from implementation import get_all_brands
import pytest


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

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_case_insensitive_and_normalized(self):
        products = [
            {'brand': '  brandname  '},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product 1'},
            {'name': 'Product 2'},
        ]
        assert get_all_brands(products) == []

    def test_sorted_output(self):
        products = [
            {'brand': 'BrandC'},
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
        ]
        assert get_all_brands(products) == ['BrandA', 'BrandB', 'BrandC']

    def test_whitespace_handling(self):
        products = [
            {'brand': '  brand  '},
            {'brand': 'brand'},
        ]
        assert get_all_brands(products) == ['Brand']