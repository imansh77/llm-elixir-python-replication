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
def mixed_case_products():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
    ]


@pytest.fixture
def invalid_brand_products():
    return [
        {'brand': None},
        {'brand': ''},
    ]


@pytest.fixture
def mixed_valid_invalid_products():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]


def test_normal_case_with_valid_brands(sample_products):
    result = get_all_brands(sample_products)
    assert result == ['Brandname1', 'Brandname2', 'Brandname3']


def test_only_invalid_or_missing_brands(invalid_brand_products):
    result = get_all_brands(invalid_brand_products)
    assert result == []


def test_mixed_with_duplicates_and_blanks(mixed_valid_invalid_products):
    result = get_all_brands(mixed_valid_invalid_products)
    assert result == ['Brandname']


def test_empty_input_list():
    result = get_all_brands([])
    assert result == []


def test_case_insensitivity_and_normalization(mixed_case_products):
    result = get_all_brands(mixed_case_products)
    assert result == ['Brandname']


def test_products_without_brand_key():
    products = [{'name': 'Product1'}, {'name': 'Product2'}]
    result = get_all_brands(products)
    assert result == []