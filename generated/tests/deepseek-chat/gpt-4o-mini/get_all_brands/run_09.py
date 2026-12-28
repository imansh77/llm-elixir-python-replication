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

    def test_case_insensitive_normalization(self):
        products = [
            {'brand': '  brandname  '},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_products_without_brand_key(self):
        products = [
            {'name': 'Product 1'},
            {'name': 'Product 2'},
        ]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_missing_brand_keys(self):
        products = [
            {'brand': 'ValidBrand'},
            {'name': 'Product 2'},
            {'brand': None},
        ]
        assert get_all_brands(products) == ['Validbrand']

    def test_brand_with_whitespace(self):
        products = [
            {'brand': '  brand with spaces  '},
            {'brand': 'BrandWithSpaces'},
        ]
        assert get_all_brands(products) == ['Brand with spaces']