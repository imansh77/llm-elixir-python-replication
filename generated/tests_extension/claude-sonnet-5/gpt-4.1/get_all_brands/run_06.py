"""
Test module for get_all_brands function.
Tests are based on the specification for extracting unique, filtered,
normalized brand names from a list of product dictionaries.
"""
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

    def test_single_product_single_brand(self):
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
    """Tests covering None, empty strings, and missing keys."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product A'}, {'name': 'Product B'}]
        assert get_all_brands(products) == []

    def test_missing_and_none_and_empty_mixed(self):
        products = [{'brand': None}, {'name': 'x'}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_non_string_brand_values_filtered(self):
        products = [
            {'brand': 123},
            {'brand': 4.5},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
        ]
        assert get_all_brands(products) == []


class TestGetAllBrandsDeduplication:
    """Tests covering deduplication and case-insensitivity."""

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

    def test_duplicate_brands_all_lowercase_and_uppercase(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_first_occurrence_determines_normalized_form(self):
        # First occurrence sets normalized form
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicates_with_different_whitespace(self):
        products = [
            {'brand': ' Adidas'},
            {'brand': 'Adidas '},
            {'brand': '  adidas  '},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiple_unique_brands_with_some_duplicates(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
            {'brand': 'nike'},
            {'brand': 'Puma'},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas', 'Puma']


class TestGetAllBrandsNormalization:
    """Tests covering normalization to capitalized format."""

    def test_all_uppercase_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_lowercase_normalized(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_normalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_leading_trailing_whitespace_normalized(self):
        products = [{'brand': '  brandname  '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multi_word_brand_capitalization(self):
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        # capitalize() lowercases rest of string apart from first letter
        assert result == ['New balance']

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']


class TestGetAllBrandsEdgeCases:
    """Tests for known edge cases from specification."""

    def test_empty_products_list(self):
        assert get_all_brands([]) == []

    def test_all_invalid_brands_returns_empty_list(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Brand'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Brand']

    def test_products_with_additional_keys(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'category': 'shoes'},
            {'brand': 'Adidas', 'price': 150, 'category': 'shoes'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_single_letter_case_variants(self):
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_brand_with_internal_whitespace_preserved(self):
        products = [{'brand': 'New Balance'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_products_with_empty_dict(self):
        products = [{}]
        assert get_all_brands(products) == []

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': 'Panasonic'},
            {'brand': '   '},
            {'brand': 'SONY'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Panasonic']