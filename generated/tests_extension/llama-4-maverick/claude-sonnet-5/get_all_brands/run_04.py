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
        {'brand': ' Brand3 '}
    ]
    expected = ['Brand1', 'Brand2', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_non_string_brands():
    products = [{'brand': 123}, {'brand': True}, {'brand': None}]
    assert get_all_brands(products) == []

def test_get_all_brands_strip_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_order_of_appearance():
    products = [{'brand': 'Brand2'}, {'brand': 'Brand1'}, {'brand': 'Brand3'}]
    expected = ['Brand2', 'Brand1', 'Brand3']
    assert get_all_brands(products) == expected

def test_get_all_brands_missing_brand_key():
    products = [{'name': 'Product1'}, {'brand': 'Brand2'}, {'name': 'Product3'}]
    expected = ['Brand2']
    assert get_all_brands(products) == expected