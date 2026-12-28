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

    def test_only_none_brands(self):
        """Test with all None brand values."""
        products = [
            {'brand': None},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_only_empty_string_brands(self):
        """Test with all empty string brand values."""
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_none_and_empty_brands(self):
        """Test with a mix of None and empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates (case-insensitive), whitespace, and blanks."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_empty_input_list(self):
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

    def test_brand_normalization_to_capitalized(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_leading_trailing_whitespace(self):
        """Test that whitespace around brand names is stripped."""
        products = [
            {'brand': '   Brandname   '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_only_brand_is_filtered(self):
        """Test that a brand consisting only of whitespace is treated as invalid."""
        products = [
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        """Test that products missing the 'brand' key are handled gracefully."""
        products = [
            {'name': 'Product1'},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_non_string_brand_values_are_filtered(self):
        """Test that non-string brand values (e.g., int, list, dict) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['Brandname']},
            {'brand': {'name': 'Brandname'}},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_preserves_first_occurrence_order(self):
        """Test that the order of first occurrence is preserved."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Alpha'},
            {'brand': 'zebra'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Alpha', 'Beta']

    def test_single_product_with_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_single_product_with_invalid_brand(self):
        """Test with a single product having an invalid brand."""
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_mixed_case_and_numbers(self):
        """Test brand names containing numbers and mixed casing."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_multiple_distinct_brands_with_various_cases(self):
        """Test multiple distinct brands with different casing patterns."""
        products = [
            {'brand': 'nike'},
            {'brand': 'Adidas'},
            {'brand': 'PUMA'},
            {'brand': 'NIKE'},
            {'brand': 'adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas', 'Puma']

    def test_brand_with_internal_whitespace_preserved(self):
        """Test that internal whitespace within brand names is preserved."""
        products = [
            {'brand': 'Brand Name'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_large_number_of_products(self):
        """Test function performance/correctness with a large list of products."""
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand999'

    def test_all_same_brand_repeated_many_times(self):
        """Test deduplication works correctly with many repeated brands."""
        products = [{'brand': 'Repeatbrand'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Repeatbrand']

    def test_return_type_is_list(self):
        """Test that the return type is a list."""
        products = [{'brand': 'Brandname'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_elements_are_strings(self):
        """Test that all elements in the returned list are strings."""
        products = [{'brand': 'Brandname1'}, {'brand': 'Brandname2'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_products_with_extra_keys(self):
        """Test that products with additional keys besides 'brand' work correctly."""
        products = [
            {'brand': 'Brandname', 'price': 100, 'name': 'Product1'},
            {'brand': 'Brandname2', 'price': 200, 'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname', 'Brandname2']

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_brand_with_numbers_only(self):
        """Test brand consisting only of numeric characters as a string."""
        products = [{'brand': '12345'}]
        result = get_all_brands(products)
        assert result == ['12345']

    def test_brand_with_special_characters(self):
        """Test brand names containing special characters."""
        products = [{'brand': "O'Brien"}]
        result = get_all_brands(products)
        assert result == ["O'brien"]

    def test_tab_and_newline_whitespace_stripped(self):
        """Test that tabs and newlines around brand names are stripped."""
        products = [{'brand': '\tBrandname\n'}]
        result = get_all_brands(products)
        assert result == ['Brandname']