import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_empty_input(self):
        assert get_all_brands([]) == []

    def test_all_none_brands(self):
        assert get_all_brands([{'brand': None}, {'brand': None}]) == []

    def test_all_empty_brands(self):
        assert get_all_brands([{'brand': ''}, {'brand': ''}]) == []

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'Brand1'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Brand2'},
        ]
        assert get_all_brands(products) == ['Brand1', 'Brand2']

    def test_duplicate_brands(self):
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand1'},
            {'brand': 'brand1'},
            {'brand': 'BRAND1'},
        ]
        assert get_all_brands(products) == ['Brand1']

    def test_case_insensitive_normalization(self):
        products = [
            {'brand': '  brand name  '},
            {'brand': 'Brand Name'},
            {'brand': 'BRAND NAME'},
        ]
        assert get_all_brands(products) == ['Brand name']

    def test_sorted_output(self):
        products = [
            {'brand': 'BrandB'},
            {'brand': 'BrandA'},
            {'brand': 'BrandC'},
        ]
        assert get_all_brands(products) == ['Branda', 'Brandb', 'Brandc']

    def test_no_brand_key_raises_keyerror(self):
        with pytest.raises(KeyError):
            get_all_brands([{'name': 'Product1'}])