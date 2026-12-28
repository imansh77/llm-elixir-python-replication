"""Comprehensive pytest tests for the get_all_brands function."""

import pytest

from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic functionality tests for get_all_brands."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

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


class TestGetAllBrandsEdgeCases:
    """Edge case tests for get_all_brands."""

    def test_empty_list_returns_empty_list(self):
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

    def test_missing_brand_key_mixed_with_valid(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand_mixed(self):
        products = [
            {'brand': '   '},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsCaseInsensitivity:
    """Tests for case-insensitivity and normalization behavior."""

    def test_lowercase_and_uppercase_treated_as_same(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_normalized_to_capitalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '  Brandname  '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_and_case_combined(self):
        products = [
            {'brand': ' Brandname '},
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_first_occurrence_order_preserved(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'Banana'},
            {'brand': 'APPLE'},
            {'brand': 'banana'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Banana']


class TestGetAllBrandsNonStringValues:
    """Tests to ensure non-string brand values are filtered out."""

    def test_integer_brand_value_ignored(self):
        products = [{'brand': 123}]
        result = get_all_brands(products)
        assert result == []

    def test_float_brand_value_ignored(self):
        products = [{'brand': 1.5}]
        result = get_all_brands(products)
        assert result == []

    def test_boolean_brand_value_ignored(self):
        products = [{'brand': True}, {'brand': False}]
        result = get_all_brands(products)
        assert result == []

    def test_list_brand_value_ignored(self):
        products = [{'brand': ['Brandname']}]
        result = get_all_brands(products)
        assert result == []

    def test_dict_brand_value_ignored(self):
        products = [{'brand': {'name': 'Brandname'}}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_mixed_with_valid_strings(self):
        products = [
            {'brand': 123},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': True},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsMultipleUniqueBrands:
    """Tests for scenarios with multiple unique brands and duplicates."""

    def test_multiple_unique_brands_preserve_order(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'Mu'},
        ]
        result = get_all_brands(products)
        assert result == ['Zeta', 'Alpha', 'Mu']

    def test_large_number_of_duplicates(self):
        products = [{'brand': 'Brandname'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_many_unique_and_duplicate_brands(self):
        products = [
            {'brand': 'A'},
            {'brand': 'b'},
            {'brand': 'C'},
            {'brand': 'a'},
            {'brand': 'B'},
            {'brand': 'c'},
        ]
        result = get_all_brands(products)
        assert result == ['A', 'B', 'C']

    def test_single_product_single_brand(self):
        products = [{'brand': 'Solo'}]
        result = get_all_brands(products)
        assert result == ['Solo']


class TestGetAllBrandsSpecialCharacters:
    """Tests for brand names containing special or unusual characters."""

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_hyphen(self):
        products = [{'brand': 'brand-name'}]
        result = get_all_brands(products)
        assert result == ['Brand-name']

    def test_brand_with_multiple_words(self):
        products = [{'brand': 'super brand name'}]
        result = get_all_brands(products)
        assert result == ['Super brand name']

    def test_brand_with_apostrophe(self):
        products = [{'brand': "brand's name"}]
        result = get_all_brands(products)
        assert result == ["Brand's name"]

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']


class TestGetAllBrandsReturnType:
    """Tests to verify the correct return type is produced."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Brandname'}])
        assert isinstance(result, list)

    def test_return_type_empty_is_list(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)