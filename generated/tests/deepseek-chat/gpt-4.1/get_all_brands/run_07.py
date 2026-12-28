import pytest
from implementation import get_all_brands

def test_empty_input():
    assert get_all_brands([]) == []

def test_all_invalid_brands():
    assert get_all_brands([{'brand': None}, {'brand': ''}]) == []

def test_single_valid_brand():
    assert get_all_brands([{'brand': 'Brandname'}]) == ['Brandname']

def test_multiple_valid_brands():
    assert get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_case_insensitivity():
    assert get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme'},
        {'brand': 'brandname'},
    ]) == ['Brandname']

def test_whitespace_normalization():
    assert get_all_brands([
        {'brand': ' Brandname '},
        {'brand': 'Brandname'},
    ]) == ['Brandname']

def test_mixed_valid_invalid():
    assert get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brandname2'},
    ]) == ['Brandname1', 'Brandname2']

def test_duplicate_normalized_brands():
    assert get_all_brands([
        {'brand': 'brand one'},
        {'brand': 'Brand One'},
        {'brand': 'BRAND ONE'},
    ]) == ['Brand one']

def test_no_brand_key():
    assert get_all_brands([
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]) == []

def test_mixed_case_whitespace():
    assert get_all_brands([
        {'brand': '  brandONE  '},
        {'brand': 'Brandone'},
        {'brand': 'BRANDONE '},
    ]) == ['Brandone']