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
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_only_invalid_or_missing_brands(self):
        """Test with None and empty string brands only."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates (case-insensitive), blanks, and None."""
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

    def test_brand_with_whitespace(self):
        """Test that brands with leading/trailing whitespace are normalized."""
        products = [
            {'brand': '  Nike  '},
            {'brand': 'nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_normalization_to_title_case(self):
        """Test that brand names are normalized to title case."""
        products = [
            {'brand': 'brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_multiple_words(self):
        """Test that multi-word brand names are title-cased correctly."""
        products = [
            {'brand': 'new balance'},
            {'brand': 'NEW BALANCE'},
        ]
        result = get_all_brands(products)
        assert result == ['New Balance']

    def test_missing_brand_key(self):
        """Test products missing the 'brand' key entirely."""
        products = [
            {'name': 'Product A'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_all_missing_brand_keys(self):
        """Test when all products are missing the 'brand' key."""
        products = [
            {'name': 'Product A'},
            {'name': 'Product B'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_single_product_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_single_product_none_brand(self):
        """Test with a single product having None as brand."""
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_single_product_empty_brand(self):
        """Test with a single product having empty string as brand."""
        products = [{'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_large_number_of_duplicates(self):
        """Test with many duplicate brands to ensure proper deduplication."""
        products = [{'brand': 'Duplicate'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Duplicate']

    def test_multiple_unique_brands_with_mixed_case_duplicates(self):
        """Test a mix of unique brands and their case variations."""
        products = [
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': 'Puma'},
            {'brand': 'PUMA'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])

    def test_return_type_is_list(self):
        """Test that the return type is always a list."""
        products = [{'brand': 'TestBrand'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        """Test that empty result is a list, not None or other type."""
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_brand_with_numbers(self):
        """Test brands containing numeric characters."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        """Test brands containing special characters like hyphens or apostrophes."""
        products = [
            {'brand': "levi's"},
            {'brand': "LEVI'S"},
        ]
        result = get_all_brands(products)
        assert result == ["Levi'S"]

    def test_all_unique_brands_no_duplicates(self):
        """Test with all unique brands and no duplicates at all."""
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
            {'brand': 'Gamma'},
            {'brand': 'Delta'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Alpha', 'Beta', 'Gamma', 'Delta'])

    def test_result_contains_no_duplicates(self):
        """Test that the result list contains no duplicate values."""
        products = [
            {'brand': 'X'},
            {'brand': 'x'},
            {'brand': 'X '},
            {'brand': ' x'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
        assert result == ['X']

    def test_mixed_valid_and_invalid_brands(self):
        """Test a realistic mix of valid, None, and empty brand values."""
        products = [
            {'brand': 'Samsung'},
            {'brand': None},
            {'brand': 'Apple'},
            {'brand': ''},
            {'brand': 'samsung'},
            {'brand': 'APPLE'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Samsung', 'Apple'])