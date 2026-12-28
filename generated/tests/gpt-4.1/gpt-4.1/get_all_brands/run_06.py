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
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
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
        {'brand': ' apple'},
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
        {'brand': 'branda'},
    ]

@pytest.fixture
def products_with_non_string_brands():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BrandX'},
        {'brand': ['BrandX']},
        {'brand': 'brandx'},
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

    def test_valid_brands_no_duplicates(self, products_with_valid_brands):
        products = products_with_valid_brands
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_duplicates_and_blanks_are_filtered(self, products_with_duplicates_and_blanks):
        products = products_with_duplicates_and_blanks
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_case_insensitivity_and_whitespace(self, products_with_mixed_cases_and_spaces):
        products = products_with_mixed_cases_and_spaces
        result = get_all_brands(products)
        assert result == ['Apple', 'Samsung']

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        products = products_with_missing_brand_key
        result = get_all_brands(products)
        # 'BrandA' and 'branda' should be deduped and normalized
        assert result == ['Branda']

    def test_non_string_brands_ignored(self, products_with_non_string_brands):
        products = products_with_non_string_brands
        result = get_all_brands(products)
        # Only 'BrandX' and 'brandx' are valid, deduped and normalized
        assert result == ['Brandx']

    def test_all_brands_are_normalized_and_unique(self):
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Sony'},
            {'brand': '  sony  '},
            {'brand': 'SoNy'},
            {'brand': 'LG'},
            {'brand': 'lg'},
            {'brand': 'Lg'},
            {'brand': '  LG'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Lg']

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 'Dell'},
            {'brand': 'dell'},
            {'brand': '  '},
            {'brand': 'HP'},
            {'brand': 'hp'},
            {'brand': 123},
            {'brand': 'Asus'},
            {'brand': 'asus'},
        ]
        result = get_all_brands(products)
        assert result == ['Dell', 'Hp', 'Asus']

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'first'},
            {'brand': 'Second'},
            {'brand': 'third'},
            {'brand': 'FIRST'},
            {'brand': 'second'},
            {'brand': 'THIRD'},
        ]
        result = get_all_brands(products)
        assert result == ['First', 'Second', 'Third']

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  canon'},
            {'brand': 'Canon  '},
            {'brand': '  CANON  '},
        ]
        result = get_all_brands(products)
        assert result == ['Canon']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'New Brand'},
            {'brand': 'new brand'},
            {'brand': '  new brand  '},
        ]
        result = get_all_brands(products)
        assert result == ['New brand']

    def test_brand_with_special_characters(self):
        products = [
            {'brand': 'O\'Reilly'},
            {'brand': 'o\'reilly'},
            {'brand': 'O\'REILLY'},
            {'brand': '  o\'reilly  '},
        ]
        result = get_all_brands(products)
        assert result == ["O'reilly"]

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'Brand#1'},
            {'brand': 'brand#1'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123', 'Brand#1']