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

    def test_missing_brand_key(self):
        # Arrange
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandZ'},
            {},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandz']

    def test_brand_with_leading_and_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  brandone  '},
            {'brand': 'BRANDONE'},
            {'brand': 'BrandTwo '},
            {'brand': ' brandtwo'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandone', 'Brandtwo']

    def test_brand_with_mixed_case_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'bRaNdMiXeD'},
            {'brand': '  BRANDMIXED  '},
            {'brand': 'brandmixed'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandmixed']

    def test_brand_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': ' BRAND!@# '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand123', 'Brand!@#']

    def test_brand_is_not_string(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': ['BrandList']},
            {'brand': {'name': 'BrandDict'}},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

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

    def test_example_from_specification_1(self):
        # Arrange
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_example_from_specification_2(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_example_from_specification_3(self):
        # Arrange
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']