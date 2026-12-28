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
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_only_invalid_or_missing_brands(self):
        """Test with None and empty string brands."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates (case-insensitive) mixed with blanks."""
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

    def test_all_none_brands(self):
        """Test with all products having None as brand."""
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        """Test with all products having empty string as brand."""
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

    def test_whitespace_trimming(self):
        """Test that leading/trailing whitespace is stripped before comparison."""
        products = [
            {'brand': '  Nike'},
            {'brand': 'Nike  '},
            {'brand': ' NIKE '},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_only_brand_is_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [{'brand': '   '}, {'brand': 'ValidBrand'}]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_valid_brand(self):
        """Test with a single valid brand."""
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_missing_brand_key(self):
        """Test that products missing the 'brand' key are handled gracefully."""
        products = [{'name': 'Product A'}, {'brand': 'Samsung'}]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_non_string_brand_values_are_ignored(self):
        """Test that non-string brand values (e.g., numbers, lists) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['Brand']},
            {'brand': {'name': 'Brand'}},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_normalization_to_capitalized_format(self):
        """Test that brand names are normalized to capitalized format."""
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME2'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname', 'Brandname2'])

    def test_mixed_case_variants_result_in_single_capitalized_output(self):
        """Test various mixed-case inputs collapse into a single normalized output."""
        products = [
            {'brand': 'mIxEdCaSe'},
        ]
        result = get_all_brands(products)
        assert result == ['Mixedcase']

    def test_multiple_unique_brands_with_some_duplicates(self):
        """Test with multiple unique brands and some duplicates among them."""
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
            {'brand': 'alpha'},
            {'brand': 'Gamma'},
            {'brand': 'BETA'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Alpha', 'Beta', 'Gamma'])

    def test_result_contains_only_strings(self):
        """Test that all elements in the result are strings."""
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_result_has_no_duplicates(self):
        """Test that the result list contains no duplicate entries."""
        products = [
            {'brand': 'Dup'},
            {'brand': 'dup'},
            {'brand': 'DUP'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
        assert result == ['Dup']

    def test_products_with_extra_keys(self):
        """Test that products with extra unrelated keys are handled correctly."""
        products = [
            {'brand': 'ExtraKeysBrand', 'price': 100, 'name': 'Product X'},
            {'brand': 'ExtraKeysBrand', 'stock': 5},
        ]
        result = get_all_brands(products)
        assert result == ['Extrakeysbrand']

    def test_large_number_of_products(self):
        """Test performance/correctness with a large number of products."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        expected = sorted([f'Brand{i}' for i in range(10)])
        assert sorted(result) == expected

    def test_brand_with_only_special_characters(self):
        """Test that brands with special characters are preserved and normalized."""
        products = [{'brand': '3M'}, {'brand': '3m'}]
        result = get_all_brands(products)
        # capitalize() on "3m" -> "3m" (first letter is not alpha, so unaffected apart from lowering rest)
        assert result == ['3m']

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'X'}, {'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_returns_list_type(self):
        """Test that the return type is a list."""
        products = [{'brand': 'TypeCheck'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_empty_products_with_no_brand_key_at_all(self):
        """Test a list of empty dictionaries with no brand key."""
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []