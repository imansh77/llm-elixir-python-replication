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
        {'name': 'Product2'},
        {'brand': 'branda'},
    ]

@pytest.fixture
def products_with_non_string_brand():
    return [
        {'brand': 123},
        {'brand': None},
        {'brand': ''},
        {'brand': 'ValidBrand'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_normal_case(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert len(result) == 3

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        # Arrange
        products = products_with_invalid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_blanks):
        # Arrange
        products = products_with_duplicates_and_blanks
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandname'] or set(result) == {'Brandname'}
        assert len(result) == 1

    def test_case_insensitivity_and_whitespace(self, products_with_mixed_cases_and_spaces):
        # Arrange
        products = products_with_mixed_cases_and_spaces
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Apple'] or set(result) == {'Apple'}
        assert len(result) == 1

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_missing_brand_key_treated_as_empty(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda'}
        assert len(result) == 1

    def test_non_string_brand_ignored(self, products_with_non_string_brand):
        # Arrange
        products = products_with_non_string_brand
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand'] or set(result) == {'Validbrand'}
        assert len(result) == 1

    def test_multiple_brands_with_various_cases_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Sony '},
            {'brand': 'samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'Samsung'},
            {'brand': '  samsung '},
            {'brand': None},
            {'brand': ''},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Sony', 'Samsung'}
        assert len(result) == 2

    def test_brand_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  BrandX  '},
            {'brand': 'brandx'},
            {'brand': 'BRANDX'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx'] or set(result) == {'Brandx'}
        assert len(result) == 1

    def test_brand_with_multiple_words(self):
        # Arrange
        products = [
            {'brand': 'the north face'},
            {'brand': 'The North Face'},
            {'brand': 'THE NORTH FACE'},
            {'brand': ' the north face '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['The North Face'] or set(result) == {'The North Face'}
        assert len(result) == 1

    def test_all_invalid_and_valid_mixed(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': ' '},
            {'brand': 'BrandB'},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2