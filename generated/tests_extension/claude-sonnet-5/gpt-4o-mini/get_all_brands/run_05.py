"""
Tests for get_all_brands function.

The implementation under test is expected to be in 'implementation.py'
located in the same directory as this test file.
"""
import pytest

from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests covering the normal/happy path scenarios."""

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
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty string, and missing brand keys."""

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

    def test_mixed_missing_and_none_and_empty(self):
        products = [{'brand': None}, {'name': 'Product2'}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand_is_invalid(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsEdgeCases:
    """Tests covering edge cases like empty lists and duplicates."""

    def test_empty_product_list(self):
        result = get_all_brands([])
        assert result == []

    def test_duplicates_with_different_case_are_merged(self):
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

    def test_brand_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_result_contains_only_unique_brands(self):
        products = [
            {'brand': 'Sony'},
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Samsung'},
            {'brand': 'samsung'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Samsung'])

    def test_normalization_to_capitalized_format(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_normalization_lowercase_input(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_normalization_mixed_case_input(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_numeric_like_brand_string(self):
        products = [{'brand': '123brand'}]
        result = get_all_brands(products)
        assert result == ['123brand']


class TestGetAllBrandsReturnType:
    """Tests to verify return type correctness."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_type_empty_is_list(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)


class TestGetAllBrandsLargeInput:
    """Tests for larger and more complex inputs."""

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'Brandname'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert sorted(result) == sorted([f'Brand{i}' for i in range(100)])

    def test_mixed_valid_invalid_large_dataset(self):
        products = (
            [{'brand': 'Brandname'} for _ in range(50)]
            + [{'brand': None} for _ in range(50)]
            + [{'brand': ''} for _ in range(50)]
            + [{'brand': 'OtherBrand'} for _ in range(50)]
        )
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname', 'Otherbrand'])