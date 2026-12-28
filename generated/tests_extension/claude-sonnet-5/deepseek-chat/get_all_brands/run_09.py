"""
Tests for get_all_brands function.

Implementation under test is located in implementation.py
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsHappyPath:
    """Tests for normal, valid inputs."""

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

    def test_multiple_distinct_brands_returns_sorted(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases like empty/None values."""

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_all_brands_none(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_brands_empty_string(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_valid_brand_keys(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Sony'},
        ]
        assert get_all_brands(products) == ['Sony']


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Tests for deduplication logic and case-insensitivity."""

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
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'ApPlE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_duplicates_with_whitespace_variations(self):
        products = [
            {'brand': ' Nike'},
            {'brand': 'Nike '},
            {'brand': '  Nike  '},
            {'brand': 'nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_distinct_brands_after_normalization(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike', 'Puma']


class TestGetAllBrandsNormalization:
    """Tests for brand name normalization/capitalization."""

    def test_all_uppercase_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        assert get_all_brands(products) == ['Brandname']

    def test_all_lowercase_normalized(self):
        products = [{'brand': 'brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_mixed_case_normalized(self):
        products = [{'brand': 'BrAnDnAmE'}]
        assert get_all_brands(products) == ['Brandname']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '   Brandname   '}]
        assert get_all_brands(products) == ['Brandname']

    def test_brand_with_internal_whitespace_preserved_after_strip(self):
        products = [{'brand': '  multi word brand  '}]
        result = get_all_brands(products)
        assert result == ['Multi word brand']


class TestGetAllBrandsInvalidValues:
    """Tests for products with non-string or whitespace-only brand values."""

    def test_brand_whitespace_only_is_filtered_out(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_brand_as_integer_is_filtered_out(self):
        products = [{'brand': 123}]
        assert get_all_brands(products) == []

    def test_brand_as_list_is_filtered_out(self):
        products = [{'brand': ['Nike']}]
        assert get_all_brands(products) == []

    def test_brand_as_dict_is_filtered_out(self):
        products = [{'brand': {'name': 'Nike'}}]
        assert get_all_brands(products) == []

    def test_brand_as_boolean_is_filtered_out(self):
        products = [{'brand': True}, {'brand': False}]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': ['list']},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike']


class TestGetAllBrandsReturnType:
    """Tests to verify the return type and structure."""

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

    def test_no_duplicate_elements_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))


class TestGetAllBrandsLargeInput:
    """Tests for larger datasets to ensure scalability of logic."""

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'Nike'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result == sorted(result)

    def test_large_mixed_valid_invalid_brands(self):
        products = []
        for i in range(50):
            products.append({'brand': f'Brand{i}'})
        for _ in range(50):
            products.append({'brand': None})
        for _ in range(50):
            products.append({'brand': ''})
        result = get_all_brands(products)
        assert len(result) == 50
</br>
</br>
</br>