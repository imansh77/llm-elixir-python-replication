"""
Comprehensive pytest test suite for get_all_brands function.

Implementation under test is expected to be located in 'implementation.py'
in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path test cases."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_valid_brand(self):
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


class TestGetAllBrandsEmptyAndInvalid:
    """Edge cases with empty input or invalid brand values."""

    def test_empty_list_returns_empty_list(self):
        assert get_all_brands([]) == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_none_and_empty(self):
        products = [{'name': 'X'}, {'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []


class TestGetAllBrandsDeduplication:
    """Test deduplication and case-insensitivity."""

    def test_duplicate_exact_case(self):
        products = [{'brand': 'Brandname'}, {'brand': 'Brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_different_case(self):
        products = [{'brand': 'brandname'}, {'brand': 'BRANDNAME'}]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_with_whitespace(self):
        products = [{'brand': 'Brandname'}, {'brand': ' Brandname '}]
        assert get_all_brands(products) == ['Brandname']

    def test_mixed_case_and_whitespace_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_case_insensitive_multiple_brands(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'adidas'},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsNormalization:
    """Test capitalization normalization."""

    def test_lowercase_brand_capitalized(self):
        products = [{'brand': 'nike'}]
        assert get_all_brands(products) == ['Nike']

    def test_uppercase_brand_capitalized(self):
        products = [{'brand': 'NIKE'}]
        assert get_all_brands(products) == ['Nike']

    def test_mixed_case_brand_capitalized(self):
        products = [{'brand': 'nIkE'}]
        assert get_all_brands(products) == ['Nike']

    def test_brand_with_leading_trailing_whitespace(self):
        products = [{'brand': '  nike  '}]
        assert get_all_brands(products) == ['Nike']

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # capitalize() only capitalizes first letter, rest lowered
        assert result == ['New balance']


class TestGetAllBrandsWhitespaceHandling:
    """Test handling of whitespace-only or blank brand strings."""

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_tab_and_newline_only_brand_is_filtered(self):
        products = [{'brand': '\t\n'}]
        assert get_all_brands(products) == []

    def test_whitespace_only_mixed_with_valid_brand(self):
        products = [{'brand': '   '}, {'brand': 'Nike'}]
        assert get_all_brands(products) == ['Nike']


class TestGetAllBrandsNonStringValues:
    """Test handling of non-string brand values."""

    def test_integer_brand_is_filtered(self):
        products = [{'brand': 123}]
        assert get_all_brands(products) == []

    def test_float_brand_is_filtered(self):
        products = [{'brand': 12.5}]
        assert get_all_brands(products) == []

    def test_boolean_brand_is_filtered(self):
        products = [{'brand': True}, {'brand': False}]
        assert get_all_brands(products) == []

    def test_list_brand_is_filtered(self):
        products = [{'brand': ['Nike']}]
        assert get_all_brands(products) == []

    def test_dict_brand_is_filtered(self):
        products = [{'brand': {'name': 'Nike'}}]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': ['invalid']},
        ]
        assert get_all_brands(products) == ['Nike']


class TestGetAllBrandsReturnType:
    """Verify output type and structure."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_empty_result_is_list(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(item, str) for item in result)

    def test_no_duplicate_elements_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))


class TestGetAllBrandsLargeInput:
    """Test with larger datasets."""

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
            products.append({'brand': f'Brand{i}'})
            products.append({'brand': f'brand{i}'})  # duplicate different case
        products.append({'brand': None})
        products.append({'brand': ''})
        result = get_all_brands(products)
        assert len(result) == 50
        assert sorted(result) == sorted([f'Brand{i}' for i in range(50)])


class TestGetAllBrandsSpecialCharacters:
    """Test brands containing special characters or numbers."""

    def test_brand_with_numbers(self):
        products = [{'brand': 'Brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_hyphen(self):
        products = [{'brand': 'coca-cola'}]
        result = get_all_brands(products)
        assert result == ['Coca-cola']

    def test_brand_with_ampersand(self):
        products = [{'brand': 'h&m'}]
        result = get_all_brands(products)
        assert result == ['H&m']

    def test_brand_with_apostrophe(self):
        products = [{'brand': "levi's"}]
        result = get_all_brands(products)
        assert result == ["Levi's"]


class TestGetAllBrandsSingleCharacter:
    """Test edge cases with single character brand names."""

    def test_single_character_lowercase(self):
        products = [{'brand': 'x'}]
        assert get_all_brands(products) == ['X']

    def test_single_character_uppercase(self):
        products = [{'brand': 'X'}]
        assert get_all_brands(products) == ['X']

    def test_single_character_duplicates_case_insensitive(self):
        products = [{'brand': 'x'}, {'brand': 'X'}]
        assert get_all_brands(products) == ['X']


class TestGetAllBrandsFixtures:
    """Test using pytest fixtures for common data setup."""

    @pytest.fixture
    def sample_products_with_valid_brands(self):
        return [
            {'brand': 'Sony'},
            {'brand': 'Samsung'},
            {'brand': 'LG'},
        ]

    @pytest.fixture
    def sample_products_with_invalid_brands(self):
        return [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]

    def test_fixture_valid_brands(self, sample_products_with_valid_brands):
        result = get_all_brands(sample_products_with_valid_brands)
        assert sorted(result) == sorted(['Sony', 'Samsung', 'Lg'])

    def test_fixture_invalid_brands(self, sample_products_with_invalid_brands):
        result = get_all_brands(sample_products_with_invalid_brands)
        assert result == []