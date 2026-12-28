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
        {},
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
def products_with_non_string_brands():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BrandX'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_in_capitalized_format(self, products_with_valid_brands):
        # Act
        result = get_all_brands(products_with_valid_brands)
        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert all(isinstance(b, str) for b in result)

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        result = get_all_brands(products_with_invalid_brands)
        assert result == []

    def test_deduplicates_and_normalizes_case_and_blanks(self, products_with_duplicates_and_blanks):
        result = get_all_brands(products_with_duplicates_and_blanks)
        assert result == ['Brandname'] or result == ['Brandname']  # Only one unique, normalized brand

    def test_case_insensitive_deduplication_and_strip(self, products_with_mixed_cases_and_spaces):
        result = get_all_brands(products_with_mixed_cases_and_spaces)
        assert result == ['Apple'] or result == ['Apple']

    def test_empty_input_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_missing_brand_key_treated_as_invalid(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        # Only 'BrandA' and 'branda' should be present, deduplicated and normalized
        assert set(result) == {'Branda'}

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandX'},
            {'brand': 'BrandX  '},
            {'brand': '  brandx  '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx'] or result == ['Brandx']

    def test_brands_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!'},
            {'brand': 'BRAND!'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brand123', 'Brand!'}

    def test_non_string_brand_values_are_ignored(self, products_with_non_string_brands):
        result = get_all_brands(products_with_non_string_brands)
        assert result == ['Brandx'] or result == ['Brandx']

    def test_all_none_and_empty_strings_returns_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_order_is_not_guaranteed(self):
        products = [
            {'brand': 'A'},
            {'brand': 'B'},
            {'brand': 'a'},
            {'brand': 'b'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'A', 'B'}