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
    assert set(get_all_brands(products)) == set(expected)

def test_get_all_brands_duplicate_brands():
    products = [{'brand': 'Brand'}, {'brand': 'Brand'}, {'brand': 'Brand'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_case_insensitive_brands():
    products = [{'brand': 'brand'}, {'brand': 'BRAND'}, {'brand': 'BrAnD'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_mixed_brands():
    products = [{'brand': 'Brand1'}, {'brand': 'brand2'}, {'brand': 'BRAND1'}, {'brand': None}, {'brand': ''}]
    expected = ['Brand1', 'Brand2']
    assert set(get_all_brands(products)) == set(expected)

def test_get_all_brands_whitespace_brands():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_missing_brand_key():
    products = [{'id': 1}, {'brand': 'Brand'}, {'name': 'Product'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_non_string_brand_values():
    products = [{'brand': 123}, {'brand': 'Brand'}, {'brand': True}]
    # The implementation does not handle non-string brand values explicitly,
    # but it should be tested for completeness. The current implementation
    # will convert non-string values to strings, so '123' and 'True' will be included.
    expected = ['123', 'Brand', 'True']
    assert set(get_all_brands(products)) == set(expected)