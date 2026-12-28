import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        """Test with valid, unique brand names."""
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        expected = ['Brandname1', 'Brandname2', 'Brandname3']
        assert get_all_brands(products) == expected

    def test_only_invalid_or_missing_brands(self):
        """Test with only None or empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with mixed valid, invalid, and duplicate brands."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_empty_input_list(self):
        """Test with an empty input list."""
        assert get_all_brands([]) == []

    def test_case_insensitivity_and_normalization(self):
        """Test case insensitivity and normalization to capitalized format."""
        products = [
            {'brand': '  brandname  '},
            {'brand': 'BRANDNAME'},
            {'brand': 'brandName'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_order_of_first_appearance(self):
        """Test that brands are returned in order of first appearance."""
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand2'},
            {'brand': 'Brand1'},
            {'brand': 'Brand3'},
        ]
        expected = ['Brand1', 'Brand2', 'Brand3']
        assert get_all_brands(products) == expected

    def test_missing_brand_key(self):
        """Test with products missing the 'brand' key."""
        products = [
            {'name': 'Product1'},
            {'name': 'Product2', 'brand': None},
        ]
        assert get_all_brands(products) == []

    def test_whitespace_only_brands(self):
        """Test with brands that are only whitespace."""
        products = [
            {'brand': '   '},
            {'brand': '\t'},
        ]
        assert get_all_brands(products) == []