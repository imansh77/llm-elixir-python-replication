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
        """Test with only None and empty string brand values."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with a mix of duplicates (different case/whitespace) and blanks."""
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
        """Test that an empty product list returns an empty list."""
        result = get_all_brands([])
        assert result == []

    def test_case_insensitive_deduplication(self):
        """Test that brands differing only in case are treated as duplicates."""
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'aPPle'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_whitespace_stripped_from_brands(self):
        """Test that leading/trailing whitespace is stripped from brand names."""
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_single_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_brand_key_missing_entirely(self):
        """Test with product dictionaries missing the 'brand' key altogether."""
        products = [
            {'name': 'Product A'},
            {'name': 'Product B'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        """Test with some products missing 'brand' key and others having valid brands."""
        products = [
            {'name': 'Product A'},
            {'brand': 'Samsung'},
            {'name': 'Product C'},
        ]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_multiple_unique_brands_with_case_variations(self):
        """Test multiple distinct brands with case variations for each."""
        products = [
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'lg'},
            {'brand': 'LG'},
            {'brand': 'Samsung'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Lg', 'Samsung'])

    def test_brand_with_only_whitespace(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [
            {'brand': '   '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_all_valid_brands_no_duplicates(self):
        """Test with all unique valid brands, no duplicates present."""
        products = [
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
            {'brand': 'Fila'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Puma', 'Reebok', 'Fila'])

    def test_result_contains_no_duplicates(self):
        """Test that the result list contains no duplicate entries."""
        products = [
            {'brand': 'Toyota'},
            {'brand': 'toyota'},
            {'brand': 'TOYOTA'},
            {'brand': 'Honda'},
            {'brand': 'honda'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
        assert sorted(result) == sorted(['Toyota', 'Honda'])

    def test_result_is_list_type(self):
        """Test that the returned type is a list."""
        products = [{'brand': 'Brandname1'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_empty_result_is_list_type(self):
        """Test that an empty result is still a list type."""
        result = get_all_brands([])
        assert isinstance(result, list)

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers(self):
        """Test with brand names containing numbers."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_multiple_words(self):
        """Test with multi-word brand names for correct title casing."""
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        assert result == ['New Balance']

    def test_large_number_of_products(self):
        """Test with a large number of products to verify correctness at scale."""
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert 'Brand0' in result
        assert 'Brand999' in result

    def test_mixed_none_empty_and_valid_brands(self):
        """Test with a complex mix of None, empty strings, and valid brands."""
        products = [
            {'brand': None},
            {'brand': 'Gucci'},
            {'brand': ''},
            {'brand': 'Prada'},
            {'brand': None},
            {'brand': 'GUCCI'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Gucci', 'Prada'])

    def test_brand_with_special_characters(self):
        """Test with brand names containing special characters like hyphens."""
        products = [
            {'brand': "h&m"},
            {'brand': "H&M"},
        ]
        result = get_all_brands(products)
        assert len(result) == 1

    def test_all_same_brand_different_whitespace(self):
        """Test that same brand with different amounts of whitespace deduplicates."""
        products = [
            {'brand': 'Zara'},
            {'brand': ' Zara'},
            {'brand': 'Zara '},
            {'brand': '  Zara  '},
        ]
        result = get_all_brands(products)
        assert result == ['Zara']