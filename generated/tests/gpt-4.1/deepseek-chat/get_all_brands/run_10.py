# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_valid_brands():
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
        {'brand': '   '},
        {'brand': None},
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

@pytest.fixture
def products_with_mixed_cases_and_spaces():
    return [
        {'brand': 'apple'},
        {'brand': 'Apple '},
        {'brand': 'APPLE'},
        {'brand': '  apple'},
        {'brand': 'aPpLe'},
        {'brand': 'Samsung'},
        {'brand': 'SAMSUNG'},
        {'brand': '  samsung  '},
        {'brand': ''},
        {'brand': None},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandA'},
        {},
        {'brand': None},
        {'brand': 'BrandB'},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BrandX'},
        {'brand': ['BrandY']},
        {'brand': 'brandx'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_in_capitalized_format(self, products_with_valid_brands):
        result = get_all_brands(products_with_valid_brands)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        result = get_all_brands(products_with_invalid_brands)
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_blanks):
        result = get_all_brands(products_with_duplicates_and_blanks)
        assert result == ['Brandname']

    def test_handles_mixed_cases_and_spaces(self, products_with_mixed_cases_and_spaces):
        result = get_all_brands(products_with_mixed_cases_and_spaces)
        assert sorted(result) == ['Apple', 'Samsung']

    def test_returns_empty_list_for_empty_input(self):
        result = get_all_brands([])
        assert result == []

    def test_ignores_missing_brand_key(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_ignores_non_string_brand_values(self, products_with_non_string_brand):
        result = get_all_brands(products_with_non_string_brand)
        assert result == ['Brandx']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
            {'brand': 'BrandB'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brands_with_all_invalid_and_valid_mixed(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': ' '},
            {'brand': 'ValidBrand'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_brands_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': 'BRAND!@#'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_brands_with_only_spaces(self):
        products = [
            {'brand': '   '},
            {'brand': '      '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brands_with_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': None},
            {'brand': 123},
            {'brand': 'BrandA'},
            {'brand': ''},
            {'brand': ['BrandB']},
            {'brand': 'branda'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']