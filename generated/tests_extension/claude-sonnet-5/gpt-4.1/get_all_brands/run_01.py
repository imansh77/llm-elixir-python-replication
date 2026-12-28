"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is located in 'implementation.py' in the
same directory as this test file.
"""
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

    def test_preserves_order_of_first_occurrence(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert result == ['Zeta', 'Alpha', 'Beta']


class TestGetAllBrandsInvalidValues:
    """Tests involving None, empty strings, or missing keys."""

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_empty_list_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'ProductA'}, {'name': 'ProductB'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        products = [
            {'name': 'NoBrandProduct'},
            {'brand': 'Sony'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}, {'brand': 'Apple'}]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_non_string_brand_values_are_filtered(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
            {'brand': 'Valid'},
        ]
        result = get_all_brands(products)
        assert result == ['Valid']


class TestGetAllBrandsDeduplication:
    """Tests for case-insensitive deduplication and normalization."""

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

    def test_duplicate_with_leading_trailing_whitespace(self):
        products = [
            {'brand': ' Adidas'},
            {'brand': 'Adidas '},
            {'brand': '  adidas  '},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiple_distinct_brands_with_some_duplicates(self):
        products = [
            {'brand': 'Puma'},
            {'brand': 'puma'},
            {'brand': 'Reebok'},
            {'brand': 'REEBOK'},
            {'brand': 'Fila'},
        ]
        result = get_all_brands(products)
        assert result == ['Puma', 'Reebok', 'Fila']


class TestGetAllBrandsNormalization:
    """Tests for correct capitalization normalization of brand names."""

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

    def test_already_capitalized_brand_unchanged(self):
        products = [{'brand': 'Brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_internal_spaces_normalized(self):
        products = [{'brand': 'BRAND NAME'}]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']


class TestGetAllBrandsEdgeCases:
    """Additional edge cases for robustness."""

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'

    def test_numeric_string_brand(self):
        products = [{'brand': '123'}]
        result = get_all_brands(products)
        assert result == ['123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "O'Neil"}]
        result = get_all_brands(products)
        assert result == ["O'neil"]

    def test_brand_with_numbers_and_letters(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_multiple_products_same_brand_different_case_order_preserved(self):
        products = [
            {'brand': 'gucci'},
            {'brand': 'Prada'},
            {'brand': 'GUCCI'},
            {'brand': 'PRADA'},
        ]
        result = get_all_brands(products)
        assert result == ['Gucci', 'Prada']

    def test_does_not_mutate_input(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        products_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == products_copy

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Nike'}])
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        result = get_all_brands([{'brand': 'Nike'}, {'brand': 'Adidas'}])
        assert all(isinstance(b, str) for b in result)