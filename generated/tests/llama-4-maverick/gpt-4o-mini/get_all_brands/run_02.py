# test_implementation.py
from implementation import get_all_brands

def test_get_all_brands_empty_list():
    assert get_all_brands([]) == []

def test_get_all_brands_no_valid_brands():
    products = [{'brand': None}, {'brand': ''}, {'brand': ' '}]
    assert get_all_brands(products) == []

def test_get_all_brands_unique_brands():
    products = [{'brand': 'Brand1'}, {'brand': 'Brand2'}, {'brand': 'Brand3'}]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_duplicate_brands():
    products = [{'brand': 'Brand'}, {'brand': 'Brand'}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_case_insensitive_brands():
    products = [{'brand': 'brand'}, {'brand': 'BRAND'}, {'brand': 'BrAnD'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_mixed_brands():
    products = [
        {'brand': 'Brand1'},
        {'brand': 'brand2'},
        {'brand': 'BRAND1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brand3'}
    ]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_brands_with_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_non_string_brand_values():
    products = [{'brand': 123}, {'brand': True}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

class TestGetAllBrandsEdgeCases:
    def test_get_all_brands_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'brand': 'Brand2'}]
        assert get_all_brands(products) == ['Brand2']

    def test_get_all_brands_empty_string_brand(self):
        products = [{'brand': ''}, {'brand': ' '}, {'brand': 'Brand'}]
        assert get_all_brands(products) == ['Brand']

    def test_get_all_brands_none_brand(self):
        products = [{'brand': None}, {'brand': 'Brand'}]
        assert get_all_brands(products) == ['Brand']