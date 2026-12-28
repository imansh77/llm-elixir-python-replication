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
        """Test with all None or empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates (case-insensitive) mixed with invalid values."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_empty_product_list(self):
        """Test with an empty list of products."""
        result = get_all_brands([])
        assert result == []

    def test_case_insensitive_deduplication(self):
        """Test that brands differing only in case are treated as duplicates."""
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'ApPlE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_brand_with_leading_trailing_whitespace(self):
        """Test that whitespace around brand names is stripped."""
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_capitalization_normalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_all_uppercase_normalized(self):
        """Test that all-uppercase brand names get normalized."""
        products = [
            {'brand': 'BRANDNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_missing_brand_key(self):
        """Test products without a 'brand' key at all."""
        products = [
            {'name': 'Product1'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_whitespace_only_brand(self):
        """Test that a brand with only whitespace is treated as invalid."""
        products = [
            {'brand': '   '},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_non_string_brand_values(self):
        """Test that non-string brand values (e.g., numbers) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['list', 'brand']},
            {'brand': {'nested': 'dict'}},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_product_single_brand(self):
        """Test with a single product having a single valid brand."""
        products = [{'brand': 'Solo'}]
        result = get_all_brands(products)
        assert result == ['Solo']

    def test_result_is_sorted(self):
        """Test that the resulting list of brands is sorted alphabetically."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']

    def test_result_type_is_list(self):
        """Test that the return type is always a list."""
        result = get_all_brands([{'brand': 'Test'}])
        assert isinstance(result, list)

    def test_result_contains_only_strings(self):
        """Test that all elements in the result are strings."""
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_large_number_of_products(self):
        """Test with a large number of products including duplicates."""
        products = [{'brand': 'Brand'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Brand']

    def test_multiple_unique_brands_with_mixed_case(self):
        """Test multiple unique brands with different casing."""
        products = [
            {'brand': 'apple'},
            {'brand': 'BANANA'},
            {'brand': 'Cherry'},
            {'brand': 'banana'},
            {'brand': 'APPLE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Banana', 'Cherry']

    def test_brand_with_numbers_in_string(self):
        """Test brand names containing digits."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        """Test brand names with special characters."""
        products = [
            {'brand': "O'Brien"},
            {'brand': "o'brien"},
        ]
        result = get_all_brands(products)
        assert result == ["O'brien"]

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_products_missing_brand_key_only(self):
        """Test when no products have the 'brand' key."""
        products = [
            {'name': 'Product1'},
            {'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_none_and_missing_keys(self):
        """Test a mix of valid brands, None values, and missing keys."""
        products = [
            {'brand': 'ValidBrand'},
            {'brand': None},
            {'name': 'NoKeyProduct'},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_brand_with_internal_whitespace_preserved(self):
        """Test that internal whitespace within brand names is preserved."""
        products = [
            {'brand': 'Brand Name'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_duplicate_brands_with_different_whitespace_and_case(self):
        """Test deduplication works with combined whitespace and case differences."""
        products = [
            {'brand': ' Nike'},
            {'brand': 'NIKE '},
            {'brand': '  nike  '},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']