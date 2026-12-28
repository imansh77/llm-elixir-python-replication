import pytest
from implementation import get_all_brands

@pytest.fixture
def sample_products_valid():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]

@pytest.fixture
def sample_products_invalid():
    return [
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def sample_products_mixed():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def sample_products_edge_cases():
    return [
        {'brand': ' '},
        {'brand': ' lowercase '},
        {'brand': 'UPPERCASE'},
        {'brand': 'MiXeDcAsE'},
        {'brand': '  spaced  '},
    ]

def test_normal_case(sample_products_valid):
    result = get_all_brands(sample_products_valid)
    assert result == ['Brandname1', 'Brandname2', 'Brandname3']
    assert len(result) == 3

def test_invalid_only(sample_products_invalid):
    result = get_all_brands(sample_products_invalid)
    assert result == []

def test_mixed_with_duplicates(sample_products_mixed):
    result = get_all_brands(sample_products_mixed)
    assert result == ['Brandname']

def test_empty_input():
    result = get_all_brands([])
    assert result == []

def test_case_normalization(sample_products_edge_cases):
    result = get_all_brands(sample_products_edge_cases)
    assert result == ['Lowercase', 'Uppercase', 'Mixedcase', 'Spaced']

def test_no_brand_key():
    result = get_all_brands([{}, {'other_key': 'value'}])
    assert result == []

def test_duplicates_different_cases():
    products = [
        {'brand': 'BRAND'},
        {'brand': 'brand'},
        {'brand': 'Brand'},
    ]
    result = get_all_brands(products)
    assert result == ['Brand']