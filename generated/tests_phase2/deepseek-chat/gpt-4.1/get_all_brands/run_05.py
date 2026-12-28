import pytest
from implementation import get_all_brands


def test_empty_input():
    assert get_all_brands([]) == []


def test_all_none_brands():
    assert get_all_brands([{'brand': None}, {'brand': None}]) == []


def test_all_empty_brands():
    assert get_all_brands([{'brand': ''}, {'brand': ''}]) == []


def test_mixed_valid_invalid_brands():
    assert get_all_brands([
        {'brand': 'Brand1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brand2'},
    ]) == ['Brand1', 'Brand2']


def test_case_insensitive_deduplication():
    assert get_all_brands([
        {'brand': 'brand'},
        {'brand': 'BRAND'},
        {'brand': 'Brand'},
    ]) == ['Brand']


def test_whitespace_normalization():
    assert get_all_brands([
        {'brand': '  brand  '},
        {'brand': 'brand\t'},
        {'brand': '\nbrand'},
    ]) == ['Brand']


def test_capitalization_normalization():
    assert get_all_brands([
        {'brand': 'bRaNd'},
        {'brand': 'BrAnD'},
    ]) == ['Brand']


def test_unique_brands():
    assert get_all_brands([
        {'brand': 'Brand1'},
        {'brand': 'Brand2'},
        {'brand': 'Brand3'},
    ]) == ['Brand1', 'Brand2', 'Brand3']


def test_missing_brand_key():
    with pytest.raises(AttributeError):
        get_all_brands([{}])