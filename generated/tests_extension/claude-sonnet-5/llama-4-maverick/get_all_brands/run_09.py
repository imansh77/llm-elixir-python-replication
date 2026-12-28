"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is expected to be located in a file named
'implementation.py' in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsNormalCases:
    """Tests for typical, expected input scenarios."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_product_single_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_preserved(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Adidas', 'Puma', 'Reebok'}
        assert len(result) == 3


class TestGetAllBrandsInvalidOrMissingBrands:
    """Tests for cases with None, empty strings, or missing brand keys."""

    def test_only_none_brands(self):
        products = [
            {'brand': None},
            {'brand': None},
        ]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product A'},
            {'name': 'Product B'},
        ]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_none(self):
        products = [
            {'name': 'Product A'},
            {'brand': None},
        ]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Tests for deduplication logic and case-insensitivity normalization."""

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

    def test_leading_trailing_whitespace_normalized(self):
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiple_duplicate_groups(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'adidas'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])

    def test_mixed_case_with_multiple_words(self):
        products = [
            {'brand': 'under armour'},
            {'brand': 'UNDER ARMOUR'},
        ]
        result = get_all_brands(products)
        assert result == ['Under Armour']


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases like empty input lists and unusual data."""

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_single_valid_brand_with_extra_keys(self):
        products = [
            {'brand': 'Sony', 'price': 100, 'category': 'Electronics'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_brand_with_numbers(self):
        products = [{'brand': '3M'}]
        result = get_all_brands(products)
        assert result == ['3M']

    def test_brand_with_special_characters(self):
        products = [{'brand': "L'Oreal"}]
        result = get_all_brands(products)
        # .title() capitalizes after apostrophes too
        assert result == ["L'Oreal"]

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 10
        assert set(result) == {f'Brand{i}' for i in range(10)}

    def test_all_same_brand_repeated_many_times(self):
        products = [{'brand': 'Samsung'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_brand_with_mixed_valid_and_invalid_entries(self):
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'Sony'},
            {'brand': ''},
            {'brand': 'Panasonic'},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Panasonic'])


class TestGetAllBrandsReturnTypeAndStructure:
    """Tests verifying output structure and type conformity."""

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

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))