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
            {'brand': '   '},
            {},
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
    def products_with_mixed_cases(self):
        return [
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE'},
            {'brand': 'aPpLe'},
        ]

    @pytest.fixture
    def products_with_whitespace(self):
        return [
            {'brand': '  BrandA  '},
            {'brand': 'branda'},
            {'brand': '  BRANDa'},
        ]

    @pytest.fixture
    def products_with_missing_brand_key(self):
        return [
            {'name': 'Product1'},
            {'brand': 'BrandX'},
            {},
            {'brand': None},
        ]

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

    def test_empty_input_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases):
        result = get_all_brands(products_with_mixed_cases)
        assert result == ['Apple'] or result == ['Apple']

    def test_trims_whitespace_and_deduplicates(self, products_with_whitespace):
        result = get_all_brands(products_with_whitespace)
        assert result == ['Branda'] or result == ['Branda']

    def test_handles_missing_brand_key(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert result == ['Brandx'] or result == ['Brandx']

    def test_multiple_brands_with_various_cases_and_blanks(self):
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY '},
            {'brand': 'Samsung'},
            {'brand': 'samsung'},
            {'brand': ''},
            {'brand': None},
            {'brand': '  '},
            {'brand': 'LG'},
            {'brand': 'lg'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Sony', 'Samsung', 'Lg'}

    def test_all_none_and_empty_strings(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!'},
            {'brand': 'brand!'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brand123', 'Brand!'}

    def test_order_is_not_guaranteed(self):
        products = [
            {'brand': 'A'},
            {'brand': 'B'},
            {'brand': 'C'},
            {'brand': 'a'},
            {'brand': 'b'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'A', 'B', 'C'}