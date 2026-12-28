import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for the get_all_brands function."""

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
        """Test with duplicates (case-insensitive), whitespace, and blanks mixed in."""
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

    def test_all_none_brands(self):
        """Test with all brand values being None."""
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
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

    def test_brand_with_leading_trailing_whitespace(self):
        """Test that whitespace around brand names is stripped."""
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_only_whitespace_is_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [{'brand': '   '}, {'brand': '\t'}, {'brand': '\n'}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        """Test that products missing the 'brand' key are handled gracefully."""
        products = [{'name': 'Product A'}, {'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_all_missing_brand_key(self):
        """Test that a list where no product has a 'brand' key returns []."""
        products = [{'name': 'Product A'}, {'name': 'Product B'}]
        result = get_all_brands(products)
        assert result == []

    def test_non_string_brand_values_ignored(self):
        """Test that non-string brand values (int, list, dict, bool) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['Nike']},
            {'brand': {'name': 'Nike'}},
            {'brand': True},
            {'brand': 3.14},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_capitalization_normalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'brandname'},
            {'brand': 'ANOTHERBRAND'},
            {'brand': 'MiXeDcAsE'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname', 'Anotherbrand', 'Mixedcase']

    def test_single_product_single_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'Samsung'}]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_preserves_order_of_first_occurrence(self):
        """Test that the order of brands follows their first occurrence."""
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Zebra'},
            {'brand': 'Mango'},
            {'brand': 'apple'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        """Test a comprehensive mix of valid, invalid, duplicate brands."""
        products = [
            {'brand': 'Coca-cola'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'COCA-COLA'},
            {'brand': '   '},
            {'brand': 'Pepsi'},
            {'brand': 123},
            {'brand': 'pepsi '},
        ]
        result = get_all_brands(products)
        assert result == ['Coca-cola', 'Pepsi']

    def test_single_character_brand(self):
        """Test with a brand name consisting of a single character."""
        products = [{'brand': 'x'}, {'brand': 'X'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers_and_symbols(self):
        """Test brands with numbers and special characters are preserved (except case)."""
        products = [{'brand': '3M'}, {'brand': 'H&M'}, {'brand': 'h&m'}]
        result = get_all_brands(products)
        assert result == ['3m', 'H&m']

    def test_returns_list_type(self):
        """Test that the return type is always a list."""
        result = get_all_brands([{'brand': 'Test'}])
        assert isinstance(result, list)

    def test_returns_empty_list_type_for_empty_input(self):
        """Test that an empty list input returns a list (not None)."""
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_large_number_of_products(self):
        """Test function performance/correctness with a larger dataset."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 10
        assert set(result) == {f'Brand{i}' for i in range(10)}

    def test_brand_with_internal_whitespace_preserved(self):
        """Test that internal whitespace within brand names is preserved (only edges stripped)."""
        products = [{'brand': '  Coca Cola  '}]
        result = get_all_brands(products)
        assert result == ['Coca cola']

    def test_does_not_mutate_input(self):
        """Test that the original input list of dictionaries is not mutated."""
        products = [{'brand': 'Nike'}, {'brand': None}]
        products_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == products_copy