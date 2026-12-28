# test_implementation.py
from implementation import get_all_brands
import pytest

def test_get_all_brands_empty_list():
    assert get_all_brands([]) == []

def test_get_all_brands_no_valid_brands():
    products = [{'brand': None}, {'brand': ''}, {'brand': ' '}]
    assert get_all_brands(products) == []

def test_get_all_brands_unique_brands():
    products = [{'brand': 'Brand1'}, {'brand': 'Brand2'}, {'brand': 'Brand3'}]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert sorted(get_all_brands(products)) == sorted(expected)

def test_get_all_brands_duplicate_brands():
    products = [{'brand': 'Brand'}, {'brand': 'Brand'}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_mixed_case_brands():
    products = [{'brand': 'brand'}, {'brand': 'BRAND'}, {'brand': 'BrAnD'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_brands_with_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_mixed_valid_and_invalid_brands():
    products = [{'brand': 'Brand1'}, {'brand': None}, {'brand': 'Brand2'}, {'brand': ''}]
    expected = ['Brand1', 'Brand2']
    assert sorted(get_all_brands(products)) == sorted(expected)

def test_get_all_brands_non_string_brand_values():
    products = [{'brand': 123}, {'brand': True}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_missing_brand_key():
    products = [{'name': 'Product1'}, {'brand': 'Brand2'}]
    assert get_all_brands(products) == ['Brand2']

def test_get_all_brands_large_input():
    num_products = 1000
    products = [{'brand': f'Brand{i}'} for i in range(num_products)]
    expected = [f'Brand{i}' for i in range(num_products)]
    assert sorted(get_all_brands(products)) == sorted(expected)