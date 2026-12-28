"""Comprehensive pytest test cases for get_all_brands function."""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path tests for get_all_brands."""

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
    """Tests handling of None, empty strings, and missing keys."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_brand_value_is_filtered(self):
        products = [{'brand': 123}, {'brand': 45.6}, {'brand': True}]
        result = get_all_brands(products)
        assert result == []

    def test_list_or_dict_as_brand_value_is_filtered(self):
        products = [{'brand': ['Nike']}, {'brand': {'name': 'Adidas'}}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsEmptyInput:
    """Tests for empty input list."""

    def test_empty_list_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_empty_list_of_empty_dicts(self):
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDeduplication:
    """Tests for deduplication and case-insensitivity."""

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_duplicate_brands_different_cases(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_first_occurrence_determines_normalized_form_position(self):
        products = [
            {'brand': 'adidas'},
            {'brand': 'nike'},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike']

    def test_brand_with_leading_trailing_whitespace_deduped(self):
        products = [
            {'brand': '  Puma  '},
            {'brand': 'puma'},
            {'brand': 'PUMA '},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']


class TestGetAllBrandsNormalization:
    """Tests for normalization/capitalization behavior."""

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

    def test_brand_with_surrounding_whitespace_stripped_and_normalized(self):
        products = [{'brand': '  nike  '}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multi_word_brand_capitalize_behavior(self):
        # str.capitalize() only capitalizes the first letter, lowercases rest
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']


class TestGetAllBrandsMixedScenarios:
    """Tests combining multiple edge cases together."""

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Samsung']

    def test_products_without_brand_key_mixed_with_valid_ones(self):
        products = [
            {'name': 'Product A'},
            {'brand': 'Lenovo'},
            {'name': 'Product B'},
            {'brand': 'lenovo'},
        ]
        result = get_all_brands(products)
        assert result == ['Lenovo']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_products_with_extra_keys_ignored(self):
        products = [
            {'brand': 'Toyota', 'price': 20000, 'model': 'Corolla'},
            {'brand': 'Honda', 'price': 22000, 'model': 'Civic'},
        ]
        result = get_all_brands(products)
        assert result == ['Toyota', 'Honda']


class TestGetAllBrandsReturnType:
    """Tests verifying the return type and structure."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Nike'}])
        assert isinstance(result, list)

    def test_return_type_empty_case_is_list(self):
        result = get_all_brands([])
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_elements_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))