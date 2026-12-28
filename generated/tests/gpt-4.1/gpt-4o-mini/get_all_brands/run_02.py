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
        {'brand': 'Apple'},
        {'brand': 'APPLE '},
        {'brand': '  apple'},
        {'brand': 'aPpLe'},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandA'},
        {'name': 'Product2'},
        {'brand': None},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': ['BrandA']},
        {'brand': {'name': 'BrandB'}},
        {'brand': None},
        {'brand': ''},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_normal_case(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        products = products_with_invalid_brands
        result = get_all_brands(products)
        assert result == []

    def test_removes_duplicates_and_blanks(self, products_with_duplicates_and_blanks):
        products = products_with_duplicates_and_blanks
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases_and_spaces):
        products = products_with_mixed_cases_and_spaces
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_empty_input_returns_empty_list(self):
        products = []
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        products = products_with_missing_brand_key
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_non_string_brand_ignored(self, products_with_non_string_brand):
        products = products_with_non_string_brand
        result = get_all_brands(products)
        assert result == []

    def test_multiple_unique_brands_with_varied_cases_and_spaces(self):
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': '  Sony '},
            {'brand': 'samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'Samsung'},
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE '},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        # Order is not guaranteed, so sort for assertion
        assert sorted(result) == ['Apple', 'Samsung', 'Sony']

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  brandx'},
            {'brand': 'brandx  '},
            {'brand': '  BRANDX  '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'brand x'},
            {'brand': 'Brand X'},
            {'brand': ' BRAND X '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand x']

    def test_all_invalid_and_missing_brand_keys(self):
        products = [
            {'name': 'Product1'},
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_brand_with_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 123},
            {'brand': 'BrandB'},
            {'brand': ['BrandC']},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brand_with_only_spaces_is_ignored(self):
        products = [
            {'brand': '   '},
            {'brand': ' '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []