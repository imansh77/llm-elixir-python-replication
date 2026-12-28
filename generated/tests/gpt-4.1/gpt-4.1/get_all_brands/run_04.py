# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_various_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
        {'brand': 'BrandA'},  # duplicate
        {'brand': 'branda'},  # duplicate, different case
        {'brand': '  brandb  '},  # duplicate, whitespace
        {'brand': None},
        {'brand': ''},
        {'brand': ' '},
        {'brand': 'BRANDC'},  # duplicate, uppercase
        {'brand': 'BrandD'},
    ]

class TestGetAllBrands:
    def test_returns_unique_normalized_brands(self, products_with_various_brands):
        # Arrange
        products = products_with_various_brands

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc', 'Brandd']

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_invalid_brands_returns_empty_list(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandX'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'brandx'},
            {'brand': '  BRANDX  '},
            {'brand': 'BrandY'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandx', 'Brandy']

    def test_brands_with_leading_and_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  brandone'},
            {'brand': 'brandtwo  '},
            {'brand': '  BRANDONE  '},
            {'brand': '  '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandone', 'Brandtwo']

    def test_brands_with_mixed_case_and_duplicates(self):
        # Arrange
        products = [
            {'brand': 'BrandZ'},
            {'brand': 'brandz'},
            {'brand': 'BRANDZ'},
            {'brand': 'BrAnDz'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandz']

    def test_brand_key_missing_in_some_products(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'not_brand': 'BrandC'},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Branda', 'Brandb']

    def test_brand_value_is_not_string(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandB'}},
            {'brand': 'BrandC'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandc']

    def test_single_valid_brand(self):
        # Arrange
        products = [
            {'brand': 'uniqueBrand'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Uniquebrand']

    def test_multiple_brands_with_same_normalized_name(self):
        # Arrange
        products = [
            {'brand': 'brandx'},
            {'brand': 'BrandX'},
            {'brand': 'BRANDX'},
            {'brand': '  brandx  '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandx']

    def test_order_preserved_first_occurrence(self):
        # Arrange
        products = [
            {'brand': 'first'},
            {'brand': 'second'},
            {'brand': 'First'},  # duplicate, should not appear again
            {'brand': 'SECOND'},  # duplicate, should not appear again
            {'brand': 'third'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['First', 'Second', 'Third']