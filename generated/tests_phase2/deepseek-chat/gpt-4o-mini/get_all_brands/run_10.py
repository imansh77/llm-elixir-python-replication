import pytest
from implementation import get_all_brands


def test_empty_input():
    assert get_all_brands([]) == []


def test_all_none_brands():
    assert get_all_brands([{'brand': None}, {'brand': None}]) == []


def test_all_empty_brands():
    assert get_all_brands([{'brand': ''}, {'brand': ''}]) == []


def test_mixed_none_and_empty_brands():
    assert get_all_brands([{'brand': None}, {'brand': ''}]) == []


def test_single_valid_brand():
    assert get_all_brands([{'brand': 'Brandname'}]) == ['Brandname']


def test_multiple_valid_brands():
    assert get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_duplicate_brands():
    assert get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'Brandname'},
        {'brand': 'Brandname'}
    ]) == ['Brandname']


def test_case_insensitive_duplicates():
    assert get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme'},
        {'brand': 'brandname'}
    ]) == ['Brandname']


def test_whitespace_normalization():
    assert get_all_brands([
        {'brand': ' Brandname '},
        {'brand': 'Brandname  '},
        {'brand': '  Brandname'}
    ]) == ['Brandname']


def test_mixed_valid_and_invalid_brands():
    assert get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': 'Brandname2'},
        {'brand': ''},
        {'brand': 'Brandname3'}
    ]) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_capitalization_normalization():
    assert get_all_brands([
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'}
    ]) == ['Brandname']


def test_no_brand_key_raises_error():
    with pytest.raises(AttributeError):
        get_all_brands([{'name': 'Product1'}])