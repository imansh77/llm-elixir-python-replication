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
    assert set(get_all_brands(products)) == set(expected)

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
    assert set(get_all_brands(products)) == set(expected)

def test_get_all_brands_strip_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_missing_brand_key():
    products = [{'id': 1}, {'brand': 'Brand'}, {'name': 'Product'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_non_string_brand_value():
    # Although the spec doesn't explicitly state what to do with non-string brand values,
    # the current implementation will convert them to strings. This test documents the behavior.
    products = [{'brand': 123}, {'brand': 'Brand'}]
    assert '123' in get_all_brands(products)
    assert 'Brand' in get_all_brands(products)