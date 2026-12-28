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
def products_with_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
    ]


@pytest.fixture
def products_with_duplicates_and_blanks():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]


def test_normal_case_with_valid_brands(sample_products):
    result = get_all_brands(sample_products)
    assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_only_invalid_or_missing_brands(products_with_invalid_brands):
    result = get_all_brands(products_with_invalid_brands)
    assert result == []


def test_mixed_with_duplicates_and_blanks(products_with_duplicates_and_blanks):
    result = get_all_brands(products_with_duplicates_and_blanks)
    assert result == ['Brandname']


def test_empty_input_list():
    result = get_all_brands([])
    assert result == []


def test_case_insensitivity_and_normalization():
    products = [
        {'brand': '  brandname  '},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    result = get_all_brands(products)
    assert result == ['Brandname']


def test_products_without_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2', 'brand': None},
    ]
    result = get_all_brands(products)
    assert result == []