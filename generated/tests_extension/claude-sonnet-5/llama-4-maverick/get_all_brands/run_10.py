"""
Comprehensive pytest test cases for get_all_brands function.

The implementation under test is located in implementation.py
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
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_product_single_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])


class TestGetAllBrandsInvalidValues:
    """Tests for filtering None and empty string brand values."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_none_and_empty_brands(self):
        products = [{'brand': None}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_empty_list_input(self):
        result = get_all_brands([])
        assert result == []

    def test_whitespace_only_brand_treated_as_empty(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'Nike'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsDeduplication:
    """Tests for case-insensitive deduplication and normalization."""

    def test_duplicate_brands_same_case(self):
        products = [{'brand': 'Brandname'}, {'brand': 'Brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_duplicate_brands_mixed_case(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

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

    def test_brand_with_leading_trailing_whitespace(self):
        products = [{'brand': '  Nike  '}, {'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_duplicate_groups(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'Adidas'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])


class TestGetAllBrandsNormalization:
    """Tests for title-case normalization of brand names."""

    def test_lowercase_brand_normalized(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_uppercase_brand_normalized(self):
        products = [{'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'nIkE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multi_word_brand_normalized(self):
        products = [{'brand': 'under armour'}]
        result = get_all_brands(products)
        assert result == ['Under Armour']

    def test_multi_word_brand_uppercase_normalized(self):
        products = [{'brand': 'UNDER ARMOUR'}]
        result = get_all_brands(products)
        assert result == ['Under Armour']


class TestGetAllBrandsOutputProperties:
    """Tests verifying output list characteristics."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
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
        assert len(result) == 1


class TestGetAllBrandsMissingKey:
    """Tests for products missing the 'brand' key entirely."""

    def test_missing_brand_key(self):
        products = [{'name': 'Product without brand'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        products = [
            {'name': 'No brand product'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_all_products_missing_brand_key(self):
        products = [{'name': 'A'}, {'name': 'B'}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsLargeInputs:
    """Tests with larger datasets."""

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert sorted(result) == sorted([f'Brand{i}' for i in range(100)])

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'Nike'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_large_mixed_dataset(self):
        products = []
        for i in range(50):
            products.append({'brand': 'Nike'})
            products.append({'brand': 'nike'})
            products.append({'brand': None})
            products.append({'brand': ''})
            products.append({'brand': f'Unique{i}'})
        result = get_all_brands(products)
        expected = ['Nike'] + [f'Unique{i}' for i in range(50)]
        assert sorted(result) == sorted(expected)


class TestGetAllBrandsSpecialCharacters:
    """Tests involving special characters and edge string cases."""

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_hyphen(self):
        products = [{'brand': 'coca-cola'}]
        result = get_all_brands(products)
        assert result == ['Coca-Cola']

    def test_brand_with_special_symbols(self):
        products = [{'brand': "levi's"}]
        result = get_all_brands(products)
        assert result == ["Levi'S"]

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']