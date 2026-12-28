import pytest
from implementation import get_all_brands

@pytest.fixture
def sample_products():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
        {'brand': 'BrAnDNAme1 '},
        {'brand': ' brandname2 '},
        {'brand': None},
        {'brand': ''},
        {'brand': 'NEWBRAND'},
    ]

def test_normal_case_with_valid_brands(sample_products):
    result = get_all_brands(sample_products)
    assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3', 'Newbrand'])

def test_empty_input():
    assert get_all_brands([]) == []

def test_only_invalid_or_missing_brands():
    assert get_all_brands([{'brand': None}, {'brand': ''}]) == []

def test_case_insensitive_deduplication():
    result = get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme'},
        {'brand': 'BRANDNAME'},
    ])
    assert result == ['Brandname']

def test_whitespace_normalization():
    result = get_all_brands([
        {'brand': '  brand1  '},
        {'brand': 'brand1'},
        {'brand': ' Brand2 '},
    ])
    assert sorted(result) == sorted(['Brand1', 'Brand2'])

def test_mixed_valid_invalid_brands():
    result = get_all_brands([
        {'brand': 'Valid1'},
        {'brand': ''},
        {'brand': None},
        {'brand': 'Valid2'},
        {'brand': ' '},
    ])
    assert sorted(result) == sorted(['Valid1', 'Valid2'])

def test_all_none_values():
    assert get_all_brands([{'brand': None}, {'brand': None}]) == []

def test_all_empty_strings():
    assert get_all_brands([{'brand': ''}, {'brand': ''}]) == []

def test_product_without_brand_key():
    assert get_all_brands([{'name': 'Product1'}, {'name': 'Product2'}]) == []

def test_capitalization_normalization():
    result = get_all_brands([
        {'brand': 'lowercase'},
        {'brand': 'UPPERCASE'},
        {'brand': 'MixedCase'},
    ])
    assert sorted(result) == sorted(['Lowercase', 'Uppercase', 'Mixedcase'])