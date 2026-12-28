import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        """Test with multiple distinct valid brand names."""
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self):
        """Test with only None and empty string brand values."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with mixed case duplicates, whitespace, and blanks."""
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

    def test_case_insensitive_deduplication(self):
        """Test that brands differing only in case are treated as duplicates."""
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_normalization_to_capitalized_format(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'ADIDAS'},
            {'brand': 'puma'},
            {'brand': 'RiBBON'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Ribbon']

    def test_brand_with_leading_trailing_whitespace(self):
        """Test that whitespace is stripped before normalization."""
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_missing_brand_key(self):
        """Test products that do not have a 'brand' key at all."""
        products = [
            {'name': 'Product A'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_whitespace_only_brand_treated_as_invalid(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [
            {'brand': '   '},
            {'brand': 'RealBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Realbrand']

    def test_non_string_brand_values_are_ignored(self):
        """Test that non-string brand values (e.g., numbers, lists) are ignored."""
        products = [
            {'brand': 123},
            {'brand': ['Brand']},
            {'brand': {'name': 'Brand'}},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_all_products_same_brand(self):
        """Test when all products share the exact same brand string."""
        products = [
            {'brand': 'SameBrand'},
            {'brand': 'SameBrand'},
            {'brand': 'SameBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Samebrand']

    def test_result_is_sorted(self):
        """Test that the returned list of brands is sorted alphabetically."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        """Test a comprehensive mix of valid, invalid, and duplicate brands."""
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': 'SONY'},
            {'brand': 'Panasonic'},
            {'brand': '   '},
            {'brand': 'panasonic '},
        ]
        result = get_all_brands(products)
        assert result == ['Panasonic', 'Sony']

    def test_returns_list_type(self):
        """Test that the return type is always a list."""
        result = get_all_brands([{'brand': 'Test'}])
        assert isinstance(result, list)

    def test_returns_empty_list_type_when_no_valid_brands(self):
        """Test that empty result is indeed a list, not None or other type."""
        result = get_all_brands([{'brand': None}])
        assert isinstance(result, list)
        assert result == []

    def test_brand_with_mixed_case_and_numbers(self):
        """Test brand names containing numbers along with mixed case letters."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_products_with_additional_keys(self):
        """Test that other keys in the product dict do not interfere."""
        products = [
            {'brand': 'Nike', 'price': 100, 'name': 'Shoes'},
            {'brand': 'Adidas', 'price': 200, 'name': 'Shirt'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike']

    def test_large_number_of_products(self):
        """Test performance and correctness with a large list of products."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        expected = sorted({f'Brand{i}' for i in range(10)})
        assert result == expected

    def test_brand_with_internal_whitespace_not_stripped(self):
        """Test that internal whitespace within a brand name is preserved."""
        products = [{'brand': 'Brand Name'}]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_duplicate_brands_with_different_whitespace_and_case(self):
        """Test deduplication combining whitespace stripping and case normalization."""
        products = [
            {'brand': ' brand '},
            {'brand': 'BRAND'},
            {'brand': 'Brand'},
            {'brand': '  BrAnD  '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand']