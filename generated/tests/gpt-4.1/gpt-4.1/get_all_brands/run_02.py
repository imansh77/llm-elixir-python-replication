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
        {'brand': 'brandY '},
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
        {'brand': 'AnotherBrand'},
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
        # Arrange
        products = empty_products
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_only_invalid_brands_returns_empty_list(self, products_with_only_invalid_brands):
        products = products_with_only_invalid_brands
        result = get_all_brands(products)
        assert result == []

    def test_all_valid_brands_no_duplicates(self, products_with_valid_brands):
        products = products_with_valid_brands
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_duplicates_and_case_variants_are_deduplicated(self, products_with_duplicates_and_case_variants):
        products = products_with_duplicates_and_case_variants
        result = get_all_brands(products)
        # 'BrandX' and 'BrandY' should each appear once, normalized
        assert result == ['Brandx', 'Brandy']

    def test_mixed_valid_and_invalid_brands(self, products_with_mixed_valid_and_invalid):
        products = products_with_mixed_valid_and_invalid
        result = get_all_brands(products)
        # 'BrandZ' and 'AnotherBrand' should appear once each, normalized
        assert result == ['Brandz', 'Anotherbrand']

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        products = products_with_missing_brand_key
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_non_string_brand_ignored(self, products_with_non_string_brand):
        products = products_with_non_string_brand
        result = get_all_brands(products)
        # Only 'BrandNum' should be included once, normalized
        assert result == ['Brandnum']

    def test_trailing_and_leading_whitespace_is_stripped(self):
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'branda'},
            {'brand': '  '},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_capitalization_normalization(self):
        products = [
            {'brand': 'brandx'},
            {'brand': 'BRANDX'},
            {'brand': 'BrandX'},
            {'brand': 'bRaNdX'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': 'BrandC'},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        # Order should be ['Branda', 'Brandb', 'Brandc']
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_internal_whitespace(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        result = get_all_brands(products)
        # Only one, normalized to 'Brand name'
        assert result == ['Brand name']

    def test_brand_with_special_characters(self):
        products = [
            {'brand': 'Brand-Name!'},
            {'brand': 'brand-name!'},
            {'brand': ' BRAND-NAME! '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand-name!']

    def test_all_none_or_empty_returns_empty(self):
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