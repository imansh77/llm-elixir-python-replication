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

    @pytest.fixture
    def products_with_mixed_cases_and_spaces(self):
        return [
            {'brand': 'apple'},
            {'brand': 'Apple '},
            {'brand': 'APPLE'},
            {'brand': '  apple'},
            {'brand': 'aPpLe'},
        ]

    @pytest.fixture
    def products_with_missing_brand_key(self):
        return [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': 'BrandB'},
        ]

    @pytest.fixture
    def products_with_non_string_brand(self):
        return [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandB'}},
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

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases_and_spaces):
        # Arrange
        products = products_with_mixed_cases_and_spaces
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Apple']

    def test_missing_brand_key_ignored(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb']

    def test_non_string_brand_values_ignored(self, products_with_non_string_brand):
        # Arrange
        products = products_with_non_string_brand
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_multiple_unique_brands_with_varied_cases_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY '},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': '  apple'},
            {'brand': 'Apple'},
            {'brand': 'apple'},
            {'brand': ''},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Sony', 'Samsung', 'Apple']

    def test_brands_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  Lenovo'},
            {'brand': 'lenovo  '},
            {'brand': '  LENOVO  '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Lenovo']

    def test_brands_with_internal_spaces_preserved(self):
        # Arrange
        products = [
            {'brand': 'big brand'},
            {'brand': 'Big Brand'},
            {'brand': 'BIG BRAND'},
            {'brand': ' big brand '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Big brand']

    def test_brands_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!'},
            {'brand': 'Brand!'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand123', 'Brand!']

    def test_all_invalid_and_missing_brands(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {},
            {'brand': 0},
            {'brand': []},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_order_of_first_appearance_preserved(self):
        # Arrange
        products = [
            {'brand': 'delta'},
            {'brand': 'Alpha'},
            {'brand': 'beta'},
            {'brand': 'ALPHA'},
            {'brand': 'Beta'},
            {'brand': 'DELTA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Delta', 'Alpha', 'Beta']