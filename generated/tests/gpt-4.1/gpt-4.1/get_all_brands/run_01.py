# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def empty_products():
    return []

@pytest.fixture
def products_with_only_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {'brand': None},
    ]

@pytest.fixture
def products_with_valid_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
    ]

@pytest.fixture
def products_with_duplicates_and_case_variants():
    return [
        {'brand': 'BrandX'},
        {'brand': 'brandx'},
        {'brand': ' BRANDX '},
        {'brand': 'BrandY'},
        {'brand': 'BRANDY'},
        {'brand': 'brandy '},
    ]

@pytest.fixture
def products_with_mixed_valid_and_invalid():
    return [
        {'brand': 'BrandZ'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'brandz'},
        {'brand': '  '},
        {'brand': 'BRANDZ'},
        {'brand': 'BrandY'},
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
        {'brand': 'BrandNum'},
        {'brand': ['BrandList']},
        {'brand': ''},
        {'brand': 'brandnum'},
    ]

class TestGetAllBrands:
    def test_empty_products_returns_empty_list(self, empty_products):
        # Arrange & Act
        result = get_all_brands(empty_products)
        # Assert
        assert result == []

    def test_only_invalid_brands_returns_empty_list(self, products_with_only_invalid_brands):
        result = get_all_brands(products_with_only_invalid_brands)
        assert result == []

    def test_all_valid_brands_are_returned(self, products_with_valid_brands):
        result = get_all_brands(products_with_valid_brands)
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_duplicates_and_case_variants_are_deduplicated(self, products_with_duplicates_and_case_variants):
        result = get_all_brands(products_with_duplicates_and_case_variants)
        assert set(result) == {'Brandx', 'Brandy'}
        assert len(result) == 2

    def test_mixed_valid_and_invalid_brands(self, products_with_mixed_valid_and_invalid):
        result = get_all_brands(products_with_mixed_valid_and_invalid)
        assert set(result) == {'Brandz', 'Brandy'}
        assert len(result) == 2

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_non_string_brand_ignored(self, products_with_non_string_brand):
        result = get_all_brands(products_with_non_string_brand)
        assert set(result) == {'Brandnum'}
        assert len(result) == 1

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'branda'},
            {'brand': '  '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brand_capitalization(self):
        products = [
            {'brand': 'brandlower'},
            {'brand': 'BRANDUPPER'},
            {'brand': 'BrandMixed'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brandlower', 'Brandupper', 'Brandmixed'}

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BrandB'},
            {'brand': 'BRANDB'},
            {'brand': 'BrandC'},
        ]
        result = get_all_brands(products)
        # Should preserve order of first unique occurrence
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_all_brands_none_or_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_no_brand_key_at_all(self):
        products = [
            {'name': 'Product1'},
            {'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_types_in_products(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'branda'},
            {'brand': 'BrandB'},
            {},
            {'brand': ['BrandList']},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']