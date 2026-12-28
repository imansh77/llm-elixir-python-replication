# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    @pytest.fixture
    def products_with_valid_brands(self):
        return [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]

    @pytest.fixture
    def products_with_invalid_brands(self):
        return [
            {'brand': None},
            {'brand': ''},
        ]

    @pytest.fixture
    def products_with_duplicates_and_blanks(self):
        return [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]

    def test_returns_unique_brands_in_order(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        # Arrange
        products = products_with_invalid_brands

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_removes_duplicates_and_blanks(self, products_with_duplicates_and_blanks):
        # Arrange
        products = products_with_duplicates_and_blanks

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brands_with_whitespace_are_trimmed_and_normalized(self):
        # Arrange
        products = [
            {'brand': '  brandX  '},
            {'brand': 'BRANDX'},
            {'brand': 'Brandx'},
            {'brand': '  '},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandx']

    def test_brands_with_mixed_case_and_duplicates(self):
        # Arrange
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Sony'},
            {'brand': 'SoNy'},
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony', 'Apple']

    def test_brands_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  Samsung'},
            {'brand': 'samsung  '},
            {'brand': '  SAMSUNG  '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Samsung']

    def test_brands_with_only_spaces_are_ignored(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': ''},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_products_missing_brand_key(self):
        # Arrange
        products = [
            {'name': 'Product 1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Branda']

    def test_brands_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand123', 'Brand!@#']

    def test_non_string_brand_values_are_ignored(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandA'}},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandA'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Branda']

    def test_order_of_first_appearance_is_preserved(self):
        # Arrange
        products = [
            {'brand': 'apple'},
            {'brand': 'samsung'},
            {'brand': 'Apple'},
            {'brand': 'SAMSUNG'},
            {'brand': 'Sony'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Apple', 'Samsung', 'Sony']