# test_get_all_brands.py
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
        {'brand': 'BRAND3'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brand1'},
        {'brand': ' brand2 '},
    ]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_strip_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_sorted_output():
    products = [{'brand': 'zbrand'}, {'brand': 'abrand'}, {'brand': 'cbrand'}]
    expected = ['Abrand', 'Brand', 'Cbrand', 'Zbrand']
    assert get_all_brands(products) == ['Abrand', 'Cbrand', 'Zbrand']

def test_get_all_brands_non_string_brand():
    products = [{'brand': 123}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

class TestGetAllBrandsEdgeCases:
    def test_missing_brand_key(self):
        products = [{'id': 1}, {'brand': 'Brand'}]
        assert get_all_brands(products) == ['Brand']

    def test_brand_key_with_non_string_value(self):
        products = [{'brand': 123}, {'brand': 'Brand'}]
        assert get_all_brands(products) == ['Brand']