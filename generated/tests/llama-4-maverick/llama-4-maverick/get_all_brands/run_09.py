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

def test_get_all_brands_case_insensitive_brands():
    products = [{'brand': 'brand'}, {'brand': 'BRAND'}, {'brand': 'BrAnD'}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_mixed_brands():
    products = [{'brand': 'Brand1'}, {'brand': 'brand2'}, {'brand': 'BRAND1'}, {'brand': None}, {'brand': ''}]
    expected = ['Brand1', 'Brand2']
    assert sorted(get_all_brands(products)) == sorted(expected)

def test_get_all_brands_brand_with_whitespace():
    products = [{'brand': ' Brand '}, {'brand': 'Brand'}, {'brand': '  Brand  '}]
    assert get_all_brands(products) == ['Brand']

def test_get_all_brands_missing_brand_key():
    products = [{'id': 1}, {'brand': 'Brand'}, {'name': 'Product'}]
    expected = ['Brand', '']
    assert sorted(get_all_brands(products)) == sorted(expected)

def test_get_all_brands_non_string_brand_value():
    products = [{'brand': 123}, {'brand': 'Brand'}]
    # Note: The implementation does not explicitly handle non-string brand values.
    # The test will fail if the implementation is not adjusted to handle this case.
    with pytest.raises(AttributeError):
        get_all_brands(products)

class TestGetAllBrandsEdgeCases:
    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        assert len(get_all_brands(products)) == 1000

    def test_products_with_and_without_brand_key(self):
        products = [{'brand': 'Brand'}, {'id': 1}, {'brand': 'Brand2'}]
        expected = ['Brand', 'Brand2']
        assert sorted(get_all_brands(products)) == sorted(expected)