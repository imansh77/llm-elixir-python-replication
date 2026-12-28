import pytest
from implementation import get_all_brands

@pytest.fixture
def sample_products():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]

@pytest.fixture
def products_with_invalids():
    return [
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def products_with_duplicates():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]

def test_normal_case(sample_products):
    result = get_all_brands(sample_products)
    assert result == ['Brandname1', 'Brandname2', 'Brandname3']

def test_only_invalid_brands(products_with_invalids):
    assert get_all_brands(products_with_invalids) == []

def test_mixed_with_duplicates(products_with_duplicates):
    assert get_all_brands(products_with_duplicates) == ['Brandname']

def test_empty_input():
    assert get_all_brands([]) == []

def test_case_normalization():
    products = [
        {'brand': 'BRAND'},
        {'brand': 'brand'},
        {'brand': ' Brand '},
    ]
    assert get_all_brands(products) == ['Brand']

def test_whitespace_trimming():
    products = [
        {'brand': '  Brand1  '},
        {'brand': 'Brand2\t'},
        {'brand': '\nBrand3\n'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']

def test_no_brand_key():
    products = [{'name': 'Product1'}, {'name': 'Product2'}]
    assert get_all_brands(products) == []

def test_missing_brand_key():
    products = [{'brand': 'Valid'}, {'not_brand': 'Invalid'}]
    assert get_all_brands(products) == ['Valid']