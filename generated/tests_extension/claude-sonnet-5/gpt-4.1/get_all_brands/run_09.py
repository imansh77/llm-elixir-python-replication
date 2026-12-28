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
        """Test with duplicates (case-insensitive) and blank values mixed in."""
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
        """Test that an empty input list returns an empty list."""
        result = get_all_brands([])
        assert result == []

    def test_all_brands_none(self):
        """Test with all brand values being None."""
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_brands_empty_string(self):
        """Test with all brand values being empty strings."""
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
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

    def test_brand_normalization_capitalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'nike'},
            {'brand': 'ADIDAS'},
            {'brand': 'PUMA'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas', 'Puma']

    def test_brand_with_leading_trailing_whitespace(self):
        """Test that whitespace is stripped from brand names."""
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_only_brand_is_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [
            {'brand': '   '},
            {'brand': '\t'},
            {'brand': '\n'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        """Test that products without a 'brand' key are handled gracefully."""
        products = [
            {'name': 'Product A'},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_non_string_brand_values_are_filtered(self):
        """Test that non-string brand values (e.g., numbers) are ignored."""
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_preserves_first_occurrence_order(self):
        """Test that the order of first occurrence is preserved."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'zebra'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']

    def test_single_product_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_single_product_invalid_brand(self):
        """Test with a single product having an invalid brand."""
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_multiword_brand_capitalization(self):
        """Test that multi-word brand names are capitalized as per str.capitalize()."""
        products = [{'brand': 'super brand name'}]
        result = get_all_brands(products)
        # str.capitalize() only capitalizes the first letter, lowercases the rest
        assert result == ['Super brand name']

    def test_mixed_valid_and_invalid_entries(self):
        """Test a realistic mix of valid, None, and empty brand entries."""
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'Samsung'},
            {'brand': ''},
            {'brand': 'sony'},
            {'brand': 'LG'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Samsung', 'Lg']

    def test_return_type_is_list(self):
        """Test that the function returns a list type."""
        products = [{'brand': 'Brandname'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_no_duplicates_in_result(self):
        """Test that the result contains no duplicate brands."""
        products = [
            {'brand': 'A'},
            {'brand': 'a'},
            {'brand': 'A '},
            {'brand': ' a'},
        ]
        result = get_all_brands(products)
        assert len(result) == 1
        assert result == ['A']

    def test_large_number_of_products(self):
        """Test with a large list of products to verify performance and correctness."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 10
        assert set(result) == {f'Brand{i}' for i in range(10)}

    def test_brand_with_numbers_in_name(self):
        """Test that brand names containing numbers are handled correctly."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        """Test that brand names with special characters are preserved."""
        products = [
            {'brand': "O'Brien"},
            {'brand': 'Coca-Cola'},
        ]
        result = get_all_brands(products)
        assert result == ["O'brien", 'Coca-cola']

    def test_empty_dict_in_products_list(self):
        """Test that a product dict without any keys doesn't cause a crash."""
        products = [{}, {'brand': 'ValidBrand'}]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_all_empty_dicts(self):
        """Test with a list of only empty dictionaries."""
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []