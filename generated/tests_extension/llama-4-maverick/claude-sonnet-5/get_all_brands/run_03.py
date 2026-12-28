# test_implementation.py
from implementation import get_all_brands
import pytest

class TestGetAllBrands:
    def test_empty_list(self):
        assert get_all_brands([]) == []

    def test_no_valid_brands(self):
        products = [{'brand': None}, {'brand': ''}, {'brand': ' '}]
        assert get_all_brands(products) == []

    def test_unique_brands(self):
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand2'},
            {'brand': 'Brand3'}
        ]
        expected = ['Brand1', 'Brand2', 'Brand3']
        assert get_all_brands(products) == expected

    def test_duplicate_brands(self):
        products = [
            {'brand': 'Brand'},
            {'brand': 'Brand'},
            {'brand': 'Brand'}
        ]
        assert get_all_brands(products) == ['Brand']

    def test_case_insensitive_brands(self):
        products = [
            {'brand': 'brand'},
            {'brand': 'BRAND'},
            {'brand': 'BrAnD'}
        ]
        assert get_all_brands(products) == ['Brand']

    def test_mixed_brands(self):
        products = [
            {'brand': 'Brand1'},
            {'brand': 'brand1'},
            {'brand': 'Brand2'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Brand3'}
        ]
        expected = ['Brand1', 'Brand2', 'Brand3']
        assert get_all_brands(products) == expected

    def test_brand_with_whitespace(self):
        products = [{'brand': '  Brand  '}]
        assert get_all_brands(products) == ['Brand']

    def test_non_string_brand(self):
        products = [{'brand': 123}, {'brand': True}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product'}]
        assert get_all_brands(products) == []

    def test_large_input(self):
        num_products = 1000
        products = [{'brand': f'Brand{i}'} for i in range(num_products)]
        expected = [f'Brand{i}' for i in range(num_products)]
        assert get_all_brands(products) == expected