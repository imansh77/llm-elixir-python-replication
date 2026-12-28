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
            {'brand': 'brandNAME'},
            {'brand': 'Brandname'},
            {'brand': 'BRANDNAME'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_product_without_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Brandname'},
            {'category': 'Electronics'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_whitespace_normalization(self):
        products = [
            {'brand': '  brand name  '},
            {'brand': 'Brand Name'},
        ]
        assert get_all_brands(products) == ['Brand name']

    def test_single_valid_brand(self):
        products = [{'brand': 'Sole Brand'}]
        assert get_all_brands(products) == ['Sole brand']