import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        """Test with a list of products having distinct valid brands."""
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_only_invalid_or_missing_brands(self):
        """Test with products having None or empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates in different cases, whitespace, and blanks."""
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

    def test_all_none_brands(self):
        """Test with all products having None as brand."""
        products = [
            {'brand': None},
            {'brand': None},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        """Test with all products having empty string as brand."""
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        result = get_all_brands(products)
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

    def test_whitespace_stripped_from_brands(self):
        """Test that leading/trailing whitespace is stripped from brand names."""
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [
            {'brand': '   '},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'Puma'}]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_missing_brand_key(self):
        """Test with a product dictionary missing the 'brand' key entirely."""
        products = [
            {'name': 'Product1'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_all_missing_brand_keys(self):
        """Test with all products missing the 'brand' key."""
        products = [
            {'name': 'Product1'},
            {'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_case_multiple_unique_brands(self):
        """Test multiple distinct brands with varying cases normalize correctly."""
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'samsung'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Apple', 'Samsung'])

    def test_brand_with_multiple_words(self):
        """Test that multi-word brand names are title-cased correctly."""
        products = [
            {'brand': 'under armour'},
            {'brand': 'UNDER ARMOUR'},
        ]
        result = get_all_brands(products)
        assert result == ['Under Armour']

    def test_result_contains_only_strings(self):
        """Ensure all elements in the result are strings."""
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand2'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_result_has_no_duplicates(self):
        """Ensure the result list contains no duplicate values."""
        products = [
            {'brand': 'Brand1'},
            {'brand': 'brand1'},
            {'brand': 'BRAND1'},
            {'brand': 'Brand2'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))

    def test_large_number_of_products(self):
        """Test with a large number of products to ensure performance/correctness."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        assert sorted(result) == sorted([f'Brand{i}' for i in range(10)])

    def test_brand_with_numbers(self):
        """Test that brand names containing numbers are handled correctly."""
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        """Test that brand names with special characters are preserved."""
        products = [
            {'brand': "O'Brien"},
            {'brand': "o'brien"},
        ]
        result = get_all_brands(products)
        assert len(result) == 1

    def test_single_character_brand(self):
        """Test with single character brand names."""
        products = [
            {'brand': 'a'},
            {'brand': 'A'},
        ]
        result = get_all_brands(products)
        assert result == ['A']

    def test_return_type_is_list(self):
        """Ensure the function returns a list type."""
        products = [{'brand': 'Brand1'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_empty_list_return_type_is_list(self):
        """Ensure empty result is still a list type."""
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []