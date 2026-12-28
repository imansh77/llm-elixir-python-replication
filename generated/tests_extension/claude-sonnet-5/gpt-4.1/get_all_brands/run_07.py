import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        """Test with multiple distinct valid brands."""
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self):
        """Test with None and empty string brands only."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates in different case and whitespace, plus blanks."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_empty_products_list(self):
        """Test with an empty list of products."""
        result = get_all_brands([])
        assert result == []

    def test_all_brands_none(self):
        """Test when all brand values are None."""
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_brands_empty_string(self):
        """Test when all brand values are empty strings."""
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_case_insensitive_deduplication(self):
        """Test that brands differing only in case are treated as duplicates."""
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'aPpLe'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_whitespace_stripped_from_brands(self):
        """Test that leading/trailing whitespace is stripped."""
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_only_brand_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        """Test products missing the 'brand' key entirely."""
        products = [{'name': 'Product1'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_non_string_brand_values_filtered(self):
        """Test that non-string brand values (e.g., numbers, lists) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['Nike']},
            {'brand': {'name': 'Nike'}},
            {'brand': 45.6},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_normalization_capitalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'BRANDNAME'},
            {'brand': 'brandname2'},
            {'brand': 'bRaNdNaMe3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname', 'Brandname2', 'Brandname3']

    def test_preserves_order_of_first_occurrence(self):
        """Test that the order of first occurrence is preserved."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
            {'brand': 'apple'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']

    def test_single_product_with_valid_brand(self):
        """Test with a single product containing a valid brand."""
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_single_product_with_invalid_brand(self):
        """Test with a single product containing an invalid brand."""
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        """Test a comprehensive mix of valid, invalid, and duplicate brands."""
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'SONY'},
            {'brand': ''},
            {'brand': 'Samsung'},
            {'brand': '   '},
            {'brand': 'sony'},
            {'brand': 'Samsung '},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Samsung']

    def test_brand_with_internal_whitespace_not_altered(self):
        """Test that internal whitespace within brand names is preserved."""
        products = [{'brand': 'Coca Cola'}]
        result = get_all_brands(products)
        assert result == ['Coca cola']

    def test_numeric_string_brand(self):
        """Test that numeric strings are treated as valid string brands."""
        products = [{'brand': '123brand'}]
        result = get_all_brands(products)
        assert result == ['123brand']

    def test_large_number_of_products(self):
        """Test function scalability with a large number of products."""
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand999'

    def test_large_number_of_duplicate_products(self):
        """Test deduplication works efficiently with many duplicates."""
        products = [{'brand': 'DuplicateBrand'} for _ in range(500)]
        result = get_all_brands(products)
        assert result == ['Duplicatebrand']

    def test_brand_key_with_missing_key_mixed_with_valid(self):
        """Test a mix of products with and without the brand key."""
        products = [
            {'name': 'NoBrandProduct'},
            {'brand': 'ValidBrand', 'name': 'ValidProduct'},
            {'other_key': 'value'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_returns_list_type(self):
        """Test that the return type is always a list."""
        result = get_all_brands([])
        assert isinstance(result, list)

    def test_returns_list_of_strings(self):
        """Test that all elements in the result are strings."""
        products = [{'brand': 'Brand1'}, {'brand': 'Brand2'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_empty_dict_products_raises_or_skips(self):
        """Test behavior with empty dictionaries (no brand key at all)."""
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_special_characters(self):
        """Test brand names containing special characters."""
        products = [{'brand': "O'Brien's"}]
        result = get_all_brands(products)
        assert result == ["O'brien's"]

    def test_brand_with_numbers_and_letters_mixed_case(self):
        """Test brand deduplication with alphanumeric mixed case brands."""
        products = [
            {'brand': 'Brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']