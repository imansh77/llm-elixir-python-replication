import pytest
from implementation import get_all_brands

@pytest.fixture
def sample_products_normal():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]

@pytest.fixture
def sample_products_invalid():
    return [
        {'brand': None},
        {'brand': ''}
    ]

@pytest.fixture
def sample_products_mixed():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]

@pytest.fixture
def sample_products_case_variations():
    return [
        {'brand': 'BRAND '},
        {'brand': ' brand'},
        {'brand': 'BrAnD'},
        {'brand': 'BRAND'},
    ]

def test_normal_case(sample_products_normal):
    assert get_all_brands(sample_products_normal) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_only_invalid_brands(sample_products_invalid):
    assert get_all_brands(sample_products_invalid) == []

def test_mixed_with_duplicates_and_blanks(sample_products_mixed):
    assert get_all_brands(sample_products_mixed) == ['Brandname']

def test_case_and_whitespace_normalization(sample_products_case_variations):
    assert get_all_brands(sample_products_case_variations) == ['Brand']

def test_empty_input_list():
    assert get_all_brands([]) == []

def test_all_empty_brands():
    products = [{'brand': ''}, {'brand': ' '}]
    assert get_all_brands(products) == []

def test_multiple_none_brands():
    products = [{'brand': None}, {'brand': None}]
    assert get_all_brands(products) == []

def test_multiple_empty_brands():
    products = [{'brand': ''}, {'brand': ''}]
    assert get_all_brands(products) == []

def test_mixed_case_with_duplicates():
    products = [
        {'brand': 'apple'},
        {'brand': 'Apple'},
        {'brand': 'APPLE'},
        {'brand': 'aPpLe'}
    ]
    assert get_all_brands(products) == ['Apple']

def test_no_brand_key():
    products = [{'other_key': 'value'}, {'another_key': 123}]
    assert get_all_brands(products) == []

def test_whitespace_handling():
    products = [
        {'brand': '  brand  '},
        {'brand': 'brand'},
    ]
    assert get_all_brands(products) == ['Brand']