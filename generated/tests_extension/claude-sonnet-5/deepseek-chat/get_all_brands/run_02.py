"""
Comprehensive pytest test suite for get_all_brands function.
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests for normal, expected use cases."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_product_with_valid_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_unordered_input(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == sorted(result)
        assert set(result) == {'Zebra', 'Apple', 'Mango'}


class TestGetAllBrandsInvalidOrMissingBrands:
    """Tests for cases where brand values are None or empty."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_brands(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_empty_list_input(self):
        assert get_all_brands([]) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product without brand key'}]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_none_brand_keys(self):
        products = [
            {'name': 'No brand key'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Tests for deduplication and case-insensitive normalization."""

    def test_duplicate_brands_exact_case(self):
        products = [{'brand': 'Brandname'}, {'brand': 'Brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_brands_mixed_case(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_case_insensitive_dedup_all_caps_and_lower(self):
        products = [
            {'brand': 'NIKE'},
            {'brand': 'nike'},
            {'brand': 'Nike'},
        ]
        assert get_all_brands(products) == ['Nike']

    def test_brand_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'adidas'},
        ]
        assert get_all_brands(products) == ['Adidas']

    def test_brand_capitalization_normalization(self):
        products = [{'brand': 'bRANDNAME'}]
        assert get_all_brands(products) == ['Brandname']


class TestGetAllBrandsSortingAndOutputFormat:
    """Tests to verify output is sorted and correctly formatted."""

    def test_output_is_sorted_alphabetically(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Mango', 'Zeta']

    def test_output_is_a_list_type(self):
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_output_contains_only_strings(self):
        products = [{'brand': 'Sony'}, {'brand': 'Lg'}]
        result = get_all_brands(products)
        assert all(isinstance(item, str) for item in result)


class TestGetAllBrandsEdgeCases:
    """Additional edge cases for robustness."""

    def test_brand_with_only_whitespace(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_brand_with_numbers_and_letters(self):
        products = [{'brand': 'brand123'}]
        assert get_all_brands(products) == ['Brand123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "o'neill"}]
        result = get_all_brands(products)
        assert result == ["O'neill"]

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        assert get_all_brands(products) == ['X']

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Repeat'} for _ in range(1000)]
        assert get_all_brands(products) == ['Repeat']

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': None},
            {'brand': 'beta'},
            {'brand': ''},
            {'brand': 'ALPHA'},
            {'brand': 'Beta'},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta']

    def test_non_string_brand_values_are_ignored(self):
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_products_with_extra_keys(self):
        products = [
            {'brand': 'Toyota', 'price': 20000, 'model': 'Corolla'},
            {'brand': 'Honda', 'price': 22000, 'model': 'Civic'},
        ]
        result = get_all_brands(products)
        assert result == ['Honda', 'Toyota']

    def test_single_product_empty_dict_raises_or_ignored(self):
        products = [{}]
        assert get_all_brands(products) == []

    def test_brand_that_is_already_capitalized(self):
        products = [{'brand': 'Puma'}]
        assert get_all_brands(products) == ['Puma']

    def test_brand_all_lowercase_multiword(self):
        products = [{'brand': 'under armour'}]
        result = get_all_brands(products)
        assert result == ['Under armour']


class TestGetAllBrandsReturnValueIntegrity:
    """Tests to ensure output does not mutate input or share references improperly."""

    def test_input_list_not_mutated(self):
        products = [{'brand': 'Brandname'}, {'brand': None}]
        original_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original_copy

    def test_repeated_calls_produce_same_result(self):
        products = [{'brand': 'Repeatable'}, {'brand': 'repeatable'}]
        first_call = get_all_brands(products)
        second_call = get_all_brands(products)
        assert first_call == second_call == ['Repeatable']