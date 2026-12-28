import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test cases for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        """Test normal case with distinct valid brands."""
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        expected = ['Brandname1', 'Brandname2', 'Brandname3']
        assert get_all_brands(products) == expected

    def test_only_invalid_or_missing_brands(self):
        """Test case with only None or empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test case with duplicates, blanks, and case variations."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_empty_input_list(self):
        """Test case with empty input list."""
        assert get_all_brands([]) == []

    def test_case_normalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'brandName'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_whitespace_handling(self):
        """Test that whitespace around brand names is stripped."""
        products = [
            {'brand': '  brandname  '},
            {'brand': 'brandname\t'},
            {'brand': '\nbrandname'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_order_preservation(self):
        """Test that the order of first occurrence is preserved."""
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand2'},
            {'brand': 'Brand1'},
            {'brand': 'Brand3'},
            {'brand': 'Brand2'},
        ]
        assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']

    def test_missing_brand_key(self):
        """Test that products missing 'brand' key are skipped."""
        products = [
            {'name': 'Product1'},
            {'brand': 'Brand1'},
            {'name': 'Product2'},
        ]
        assert get_all_brands(products) == ['Brand1']

    def test_non_string_brand_values(self):
        """Test that non-string brand values are skipped."""
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': {'nested': 'dict'}},
            {'brand': 'ValidBrand'},
        ]
        assert get_all_brands(products) == ['Validbrand']