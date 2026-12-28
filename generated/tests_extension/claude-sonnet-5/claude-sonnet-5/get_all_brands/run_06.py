"""Comprehensive pytest test cases for get_all_brands implementation."""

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
        assert get_all_brands([]) == []

    def test_all_none_brands_returns_empty_list(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands_returns_empty_list(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product A'}, {'name': 'Product B'}]
        assert get_all_brands(products) == []

    def test_mix_of_missing_and_valid_brand_keys(self):
        products = [
            {'name': 'Product A'},
            {'brand': 'Acme'},
        ]
        assert get_all_brands(products) == ['Acme']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_single_valid_brand(self):
        products = [{'brand': 'SoloBrand'}]
        assert get_all_brands(products) == ['Solobrand']


class TestGetAllBrandsCaseInsensitivity:
    """Tests for case-insensitive deduplication and normalization."""

    def test_case_insensitive_duplicates_collapsed(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_normalization_to_capitalized_format(self):
        products = [{'brand': 'brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_normalization_from_all_caps(self):
        products = [{'brand': 'BRANDNAME'}]
        assert get_all_brands(products) == ['Brandname']

    def test_normalization_from_mixed_case(self):
        products = [{'brand': 'bRaNdNaMe'}]
        assert get_all_brands(products) == ['Brandname']

    def test_strip_whitespace_before_normalizing(self):
        products = [{'brand': '  brandname  '}]
        assert get_all_brands(products) == ['Brandname']

    def test_first_occurrence_casing_determines_output(self):
        # The normalized (capitalized) form is used, based on first occurrence.
        products = [
            {'brand': 'ACME'},
            {'brand': 'acme'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']
        assert len(result) == 1


class TestGetAllBrandsOrdering:
    """Tests to ensure order of first appearance is preserved."""

    def test_order_preserved_with_no_duplicates(self):
        products = [
            {'brand': 'Charlie'},
            {'brand': 'Alpha'},
            {'brand': 'Bravo'},
        ]
        result = get_all_brands(products)
        assert result == ['Charlie', 'Alpha', 'Bravo']

    def test_order_preserved_with_duplicates_interspersed(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Bravo'},
            {'brand': 'alpha'},
            {'brand': 'Charlie'},
            {'brand': 'BRAVO'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Bravo', 'Charlie']


class TestGetAllBrandsInvalidTypes:
    """Tests for non-string brand values that should be filtered out."""

    def test_numeric_brand_value_filtered_out(self):
        products = [{'brand': 123}]
        assert get_all_brands(products) == []

    def test_list_brand_value_filtered_out(self):
        products = [{'brand': ['Acme']}]
        assert get_all_brands(products) == []

    def test_dict_brand_value_filtered_out(self):
        products = [{'brand': {'name': 'Acme'}}]
        assert get_all_brands(products) == []

    def test_boolean_brand_value_filtered_out(self):
        products = [{'brand': True}, {'brand': False}]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 123},
            {'brand': 'ValidBrand'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Validbrand']


class TestGetAllBrandsLargeInput:
    """Tests with larger or more complex inputs."""

    def test_many_duplicate_brands(self):
        products = [{'brand': 'Repeat'} for _ in range(100)]
        assert get_all_brands(products) == ['Repeat']

    def test_many_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(50)]
        result = get_all_brands(products)
        expected = [f'Brand{i}'.capitalize() for i in range(50)]
        assert result == expected

    def test_large_mixed_dataset(self):
        products = (
            [{'brand': 'Alpha'}] * 10
            + [{'brand': None}] * 5
            + [{'brand': ''}] * 5
            + [{'brand': 'Beta'}] * 10
            + [{'brand': 'ALPHA'}] * 3
        )
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta']


class TestGetAllBrandsReturnType:
    """Tests confirming the return type and immutability of input."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Acme'}])
        assert isinstance(result, list)

    def test_return_type_is_list_when_empty(self):
        result = get_all_brands([])
        assert isinstance(result, list)

    def test_input_list_not_mutated(self):
        products = [{'brand': 'Acme'}, {'brand': None}]
        original_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original_copy

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Acme'}, {'brand': 'Beta'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)