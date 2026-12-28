"""Comprehensive pytest test suite for get_all_brands function."""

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

    def test_preserves_order_of_first_occurrence(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert result == ['Zeta', 'Alpha', 'Beta']


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty strings, and missing keys."""

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_empty_list_input(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_valid_keys(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_brand_value_filtered(self):
        products = [{'brand': 123}, {'brand': True}, {'brand': ['x']}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDeduplication:
    """Tests covering deduplication and normalization behavior."""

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

    def test_deduplication_keeps_first_occurrence_normalized_form(self):
        products = [
            {'brand': 'nIkE'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_trimmed_before_dedup(self):
        products = [
            {'brand': '  Puma'},
            {'brand': 'Puma  '},
            {'brand': ' PUMA '},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_multiple_distinct_brands_with_duplicates(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'adidas'},
            {'brand': 'NIKE'},
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas', 'Puma']


class TestGetAllBrandsNormalization:
    """Tests for capitalization normalization of brand names."""

    def test_lowercase_brand_capitalized(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_uppercase_brand_capitalized(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_brand_capitalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_already_capitalized_brand_unchanged(self):
        products = [{'brand': 'Brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multi_word_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # str.capitalize() lowercases the rest of the string.
        assert result == ['New balance']


class TestGetAllBrandsEdgeCases:
    """Additional edge case tests."""

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers(self):
        products = [{'brand': '7for9'}]
        result = get_all_brands(products)
        assert result == ['7for9']

    def test_brand_with_special_characters(self):
        products = [{'brand': "O'Neill"}]
        result = get_all_brands(products)
        assert result == ["O'neill"]

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_returns_list_type(self):
        products = [{'brand': 'Test'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_returns_empty_list_type_when_no_valid_brands(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert len(result) == 0

    def test_does_not_mutate_input(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ]
        products_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == products_copy

    def test_extra_keys_in_product_dict_ignored(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'name': 'Shoe'},
            {'brand': 'Adidas', 'price': 200},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']

    def test_single_product_with_none_brand(self):
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_tab_and_newline_whitespace_brand_filtered(self):
        products = [{'brand': '\t\n  '}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_leading_trailing_whitespace_normalized(self):
        products = [{'brand': '  Sony  '}]
        result = get_all_brands(products)
        assert result == ['Sony']