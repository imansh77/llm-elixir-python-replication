"""Tests for get_all_brands function in implementation.py."""

import pytest

from implementation import get_all_brands


class TestGetAllBrandsHappyPath:
    """Tests covering normal, expected usage scenarios."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_valid_brand(self):
        products = [{'brand': 'Nike'}]
        assert get_all_brands(products) == ['Nike']

    def test_multiple_distinct_brands_preserve_order(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        assert get_all_brands(products) == ['Adidas', 'Puma', 'Reebok']


class TestGetAllBrandsDeduplication:
    """Tests covering case-insensitive deduplication logic."""

    def test_mixed_case_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_brands_different_cases(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'ApPlE'},
        ]
        assert get_all_brands(products) == ['Apple']

    def test_duplicates_with_whitespace_variations(self):
        products = [
            {'brand': 'Sony'},
            {'brand': ' Sony '},
            {'brand': 'sony  '},
            {'brand': '  SONY'},
        ]
        assert get_all_brands(products) == ['Sony']

    def test_first_occurrence_determines_order(self):
        products = [
            {'brand': 'zebra'},
            {'brand': 'Apple'},
            {'brand': 'ZEBRA'},
        ]
        assert get_all_brands(products) == ['Zebra', 'Apple']


class TestGetAllBrandsInvalidValues:
    """Tests covering filtering of None, empty strings, and missing keys."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_valid_brand_keys(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Samsung'},
        ]
        assert get_all_brands(products) == ['Samsung']

    def test_non_string_brand_values_are_filtered(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
        ]
        assert get_all_brands(products) == []

    def test_non_string_mixed_with_valid_string(self):
        products = [
            {'brand': 123},
            {'brand': 'ValidBrand'},
            {'brand': None},
        ]
        assert get_all_brands(products) == ['Validbrand']


class TestGetAllBrandsEdgeCases:
    """Tests covering edge cases like empty input lists."""

    def test_empty_products_list(self):
        assert get_all_brands([]) == []

    def test_single_product_empty_dict(self):
        products = [{}]
        assert get_all_brands(products) == []

    def test_all_empty_dicts(self):
        products = [{}, {}, {}]
        assert get_all_brands(products) == []

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'

    def test_all_same_brand_many_times(self):
        products = [{'brand': 'Repeat'} for _ in range(50)]
        assert get_all_brands(products) == ['Repeat']


class TestGetAllBrandsNormalization:
    """Tests covering capitalization/normalization behavior."""

    def test_all_lowercase_brand(self):
        products = [{'brand': 'nike'}]
        assert get_all_brands(products) == ['Nike']

    def test_all_uppercase_brand(self):
        products = [{'brand': 'NIKE'}]
        assert get_all_brands(products) == ['Nike']

    def test_mixed_case_brand(self):
        products = [{'brand': 'nIkE'}]
        assert get_all_brands(products) == ['Nike']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '  Nike  '}]
        assert get_all_brands(products) == ['Nike']

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'UNDER ARMOUR'}]
        assert get_all_brands(products) == ['Under armour']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        assert get_all_brands(products) == ['X']


class TestGetAllBrandsReturnType:
    """Tests verifying the return type and structure of output."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_empty_result_is_list_not_none(self):
        result = get_all_brands([])
        assert result == []
        assert result is not None
        assert isinstance(result, list)