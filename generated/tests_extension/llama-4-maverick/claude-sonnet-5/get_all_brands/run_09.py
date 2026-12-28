# test_implementation.py
from implementation import get_all_brands
import pytest

class TestGetAllBrands:
    def test_normal_case(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        expected = ['Brandname1', 'Brandname2', 'Brandname3']
        assert get_all_brands(products) == expected

    def test_only_invalid_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_mixed_brands(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_empty_input_list(self):
        products = []
        expected = []
        assert get_all_brands(products) == expected

    def test_case_insensitivity(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrAnDNAme'},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_strip_whitespace(self):
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_non_string_brand_values(self):
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': None},
        ]
        expected = []
        assert get_all_brands(products) == expected

    def test_products_without_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Brandname'},
            {'price': 10.99},
        ]
        expected = ['Brandname']
        assert get_all_brands(products) == expected

    def test_large_input(self):
        num_products = 1000
        products = [{'brand': f'Brand{i}'} for i in range(num_products)]
        expected = [f'Brand{i}' for i in range(num_products)]
        assert get_all_brands(products) == expected

def test_get_all_brands_type_hinting():
    products = [{'brand': 'Brandname'}]
    result = get_all_brands(products)
    assert isinstance(result, list)
    assert all(isinstance(brand, str) for brand in result)