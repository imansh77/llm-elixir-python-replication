"""Comprehensive pytest test cases for get_all_brands function."""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsHappyPath:
    """Tests for standard, valid input scenarios."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_valid_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_preserve_order(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Reebok']


class TestGetAllBrandsInvalidValues:
    """Tests for None, empty strings, and missing keys."""

    def test_only_none_and_empty_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_empty_input_list(self):
        result = get_all_brands([])
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_mix_of_missing_and_none_brand(self):
        products = [
            {'brand': None},
            {'name': 'NoBrandKey'},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_brand_value(self):
        products = [{'brand': 123}, {'brand': 45.6}, {'brand': True}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Tests for deduplication and case-insensitive normalization."""

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_case_insensitive_duplicates(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicates_with_whitespace_variations(self):
        products = [
            {'brand': ' Adidas'},
            {'brand': 'Adidas '},
            {'brand': '  ADIDAS  '},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_first_occurrence_determines_capitalization(self):
        products = [
            {'brand': 'BRANDNAME'},
            {'brand': 'brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multiple_unique_brands_with_some_duplicates(self):
        products = [
            {'brand': 'Sony'},
            {'brand': 'sony'},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'LG'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Samsung', 'Lg']


class TestGetAllBrandsNormalization:
    """Tests for correct capitalization normalization behavior."""

    def test_all_uppercase_brand_normalized(self):
        products = [{'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_all_lowercase_brand_normalized(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'nIkE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_with_leading_trailing_whitespace_normalized(self):
        products = [{'brand': '  nike  '}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'super brand'}]
        result = get_all_brands(products)
        # capitalize() only capitalizes the first letter, lowercases rest
        assert result == ['Super brand']


class TestGetAllBrandsMixedScenarios:
    """Tests combining various edge cases together."""

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': None},
            {'brand': 'ALPHA'},
            {'brand': ''},
            {'brand': 'Beta'},
            {'brand': '   '},
            {'brand': 'beta'},
            {'brand': 'Gamma'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta', 'Gamma']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_product_with_extra_keys_ignored(self):
        products = [
            {'brand': 'Toyota', 'price': 20000, 'in_stock': True},
            {'brand': 'Honda', 'price': 22000, 'in_stock': False},
        ]
        result = get_all_brands(products)
        assert result == ['Toyota', 'Honda']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_numeric_string_brand(self):
        products = [{'brand': '123brand'}]
        result = get_all_brands(products)
        assert result == ['123brand']


class TestGetAllBrandsReturnType:
    """Tests to ensure the return type and structure are correct."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)