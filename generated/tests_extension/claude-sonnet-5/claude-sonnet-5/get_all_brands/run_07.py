"""Tests for get_all_brands function from implementation.py"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests covering standard, expected use cases."""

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

    def test_preserves_first_occurrence_order(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty, and missing brand values."""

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
        products = [{'name': 'Product without brand key'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_valid_keys(self):
        products = [
            {'name': 'No brand here'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_brand_value_is_filtered(self):
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': [1, 2, 3]},
            {'brand': {'nested': 'dict'}},
        ]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDeduplication:
    """Tests covering duplicate and case-insensitive brand handling."""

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

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicate_with_leading_trailing_whitespace(self):
        products = [
            {'brand': ' Adidas'},
            {'brand': 'Adidas '},
            {'brand': '  adidas  '},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiple_distinct_brands_with_duplicates(self):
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
    """Tests covering brand name normalization to capitalized format."""

    def test_all_uppercase_brand_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_lowercase_brand_normalized(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_leading_trailing_whitespace_normalized(self):
        products = [{'brand': '  brandname  '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multi_word_brand_normalization(self):
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        # capitalize() lowercases all but the first character
        assert result == ['New balance']


class TestGetAllBrandsEdgeCases:
    """Tests covering additional edge cases and robustness."""

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand999'

    def test_all_same_brand_repeated_many_times(self):
        products = [{'brand': 'Repeat'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Repeat']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "O'Brien"}]
        result = get_all_brands(products)
        assert result == ["O'brien"]

    def test_does_not_mutate_input(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
        ]
        original_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original_copy

    def test_return_type_is_list(self):
        products = [{'brand': 'Test'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_result_contains_only_strings(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_extra_keys_in_product_dict_ignored(self):
        products = [
            {'brand': 'Extra', 'price': 100, 'name': 'Widget'},
        ]
        result = get_all_brands(products)
        assert result == ['Extra']