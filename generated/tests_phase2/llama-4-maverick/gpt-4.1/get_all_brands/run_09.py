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
        {'brand': ' Brand3 '},
    ]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_strips_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_non_string_brands():
    products = [{'brand': 123}, {'brand': None}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_large_input():
    num_products = 1000
    products = [{'brand': f'Brand{i}'} for i in range(num_products)]
    expected = [f'Brand{i}' for i in range(num_products)]
    assert get_all_brands(products) == expected

class TestGetAllBrandsEdgeCases:
    def test_all_none_brands(self):
        products = [{'brand': None} for _ in range(10)]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''} for _ in range(10)]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string_brands(self):
        products = [{'brand': None}, {'brand': ''}, {'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_brands_with_leading_trailing_whitespace(self):
        products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
        assert get_all_brands(products) == ['Brand']