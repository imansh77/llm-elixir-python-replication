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
        {'brand': None},
        {},
        {'brand': 'branda'},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BrandX'},
        {'brand': False},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_normal_case(self, products_with_valid_brands):
        # AAA: Arrange, Act, Assert
        result = get_all_brands(products_with_valid_brands)
        assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        result = get_all_brands(products_with_invalid_brands)
        assert result == []

    def test_removes_duplicates_and_blanks(self, products_with_duplicates_and_blanks):
        result = get_all_brands(products_with_duplicates_and_blanks)
        assert result == ['Brandname']

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases_and_spaces):
        result = get_all_brands(products_with_mixed_cases_and_spaces)
        assert result == ['Apple']

    def test_empty_input_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        # 'BrandA' and 'branda' should be deduped and normalized to 'Branda'
        assert result == ['Branda']

    def test_non_string_brand_ignored(self, products_with_non_string_brand):
        result = get_all_brands(products_with_non_string_brand)
        assert result == ['Brandx']

    def test_multiple_brands_with_various_cases_and_spaces(self):
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': '  Sony '},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'samsung '},
            {'brand': 'LG'},
            {'brand': 'lg'},
            {'brand': 'Lg'},
            {'brand': ''},
            {'brand': None},
        ]
        result = get_all_brands(products)
        # All brands should be normalized and deduped
        assert sorted(result) == ['Lg', 'Samsung', 'Sony']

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
            {'brand': 'Brand X'},
            {'brand': 'brand x'},
            {'brand': ' BRAND X '},
        ]
        result = get_all_brands(products)
        # Only first letter is capitalized, internal spaces preserved
        assert result == ['Brand x']

    def test_all_invalid_and_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {},
            {'brand': '   '},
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

    def test_brand_with_only_spaces(self):
        products = [
            {'brand': '   '},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_output_is_list(self, products_with_valid_brands):
        result = get_all_brands(products_with_valid_brands)
        assert isinstance(result, list)