"""
Comprehensive pytest test cases for get_all_brands function.

Test module for implementation.py containing get_all_brands.
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsNormalCases:
    """Tests for typical/happy-path scenarios."""

    def test_multiple_unique_brands(self):
        # Arrange
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])
        assert len(result) == 3

    def test_single_brand(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_brands_with_different_cases_normalized(self):
        # Arrange
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'NiKe'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_brands_with_leading_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas']


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases as described in specification."""

    def test_empty_product_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_none_brands(self):
        # Arrange
        products = [{'brand': None}, {'brand': None}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_empty_string_brands(self):
        # Arrange
        products = [{'brand': ''}, {'brand': ''}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_none_and_empty_string(self):
        # Arrange
        products = [{'brand': None}, {'brand': ''}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_duplicates_and_blanks(self):
        # Arrange
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']

    def test_whitespace_only_brand_is_filtered(self):
        # Arrange
        products = [{'brand': '   '}, {'brand': 'ValidBrand'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Validbrand']

    def test_missing_brand_key(self):
        # Arrange
        products = [{'name': 'Product1'}, {'brand': 'Sony'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony']

    def test_all_missing_brand_keys(self):
        # Arrange
        products = [{'name': 'Product1'}, {'name': 'Product2'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []


class TestGetAllBrandsNormalization:
    """Tests specifically for brand name normalization behavior."""

    def test_capitalized_output_from_lowercase_input(self):
        # Arrange
        products = [{'brand': 'sony'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony']

    def test_capitalized_output_from_uppercase_input(self):
        # Arrange
        products = [{'brand': 'SONY'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony']

    def test_capitalized_output_from_mixed_case_input(self):
        # Arrange
        products = [{'brand': 'sOnY'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony']

    def test_multi_word_brand_capitalization(self):
        # Arrange
        products = [{'brand': 'new balance'}]

        # Act
        result = get_all_brands(products)

        # Assert
        # capitalize() only capitalizes first letter, lowercases rest
        assert result == ['New balance']

    def test_brand_with_numbers(self):
        # Arrange
        products = [{'brand': 'brand123'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand123']


class TestGetAllBrandsDataTypes:
    """Tests for non-string brand values and type handling."""

    def test_non_string_brand_value_integer(self):
        # Arrange
        products = [{'brand': 123}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_non_string_brand_value_float(self):
        # Arrange
        products = [{'brand': 1.5}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_non_string_brand_value_boolean(self):
        # Arrange
        products = [{'brand': True}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_non_string_brand_value_list(self):
        # Arrange
        products = [{'brand': ['Nike']}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_non_string_brand_value_dict(self):
        # Arrange
        products = [{'brand': {'name': 'Nike'}}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_valid_and_invalid_types(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsReturnProperties:
    """Tests verifying general properties of the return value."""

    def test_return_type_is_list(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        # Arrange
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_elements_in_result(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert len(result) == len(set(result))
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsLargeInput:
    """Tests for scalability and larger input scenarios."""

    def test_large_number_of_products_with_duplicates(self):
        # Arrange
        products = [{'brand': 'Brand' + str(i % 10)} for i in range(1000)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert len(result) == 10
        expected = {f'Brand{i}' for i in range(10)}
        assert set(result) == expected

    def test_large_number_of_products_all_invalid(self):
        # Arrange
        products = [{'brand': None} for _ in range(500)] + [{'brand': ''} for _ in range(500)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []