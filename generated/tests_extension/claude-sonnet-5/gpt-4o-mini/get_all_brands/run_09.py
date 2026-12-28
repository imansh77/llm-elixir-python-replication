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
        assert get_all_brands(products) == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with duplicates (case-insensitive) mixed with blanks/None."""
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_empty_input_list(self):
        """Test with an empty list of products."""
        assert get_all_brands([]) == []

    def test_all_none_brands(self):
        """Test with all brand values as None."""
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        """Test with all brand values as empty strings."""
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_case_insensitive_deduplication(self):
        """Test that different case variations of same brand are deduplicated."""
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_stripped_from_brands(self):
        """Test that leading/trailing whitespace is stripped."""
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [{'brand': '   '}, {'brand': 'Puma'}]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_missing_brand_key(self):
        """Test products missing the 'brand' key entirely."""
        products = [{'name': 'Product1'}, {'brand': 'Reebok'}]
        result = get_all_brands(products)
        assert result == ['Reebok']

    def test_non_string_brand_values_filtered(self):
        """Test that non-string brand values (e.g., int, list) are filtered out."""
        products = [
            {'brand': 123},
            {'brand': ['Nike']},
            {'brand': {'name': 'Adidas'}},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_product_valid_brand(self):
        """Test with a single product having a valid brand."""
        products = [{'brand': 'SoloBrand'}]
        assert get_all_brands(products) == ['Solobrand']

    def test_multiple_unique_brands_unordered(self):
        """Test uniqueness is preserved for multiple distinct brands (order-independent check)."""
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
            {'brand': 'Gamma'},
            {'brand': 'alpha'},
            {'brand': 'BETA'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Alpha', 'Beta', 'Gamma'])

    def test_brand_capitalization_normalization(self):
        """Test that brand names are normalized to capitalized format."""
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_uppercase_brand(self):
        """Test brand given fully in uppercase is normalized."""
        products = [{'brand': 'UPPERCASE'}]
        result = get_all_brands(products)
        assert result == ['Uppercase']

    def test_all_lowercase_brand(self):
        """Test brand given fully in lowercase is normalized."""
        products = [{'brand': 'lowercase'}]
        result = get_all_brands(products)
        assert result == ['Lowercase']

    def test_result_is_list_type(self):
        """Test that the return type is a list."""
        products = [{'brand': 'TestBrand'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_result_contains_only_strings(self):
        """Test that all elements in the result are strings."""
        products = [{'brand': 'BrandA'}, {'brand': 'BrandB'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_large_number_of_products(self):
        """Test with a large number of products including duplicates."""
        products = [{'brand': f'Brand{i % 10}'} for i in range(1000)]
        result = get_all_brands(products)
        assert sorted(result) == sorted([f'Brand{i}' for i in range(10)])

    def test_mixed_valid_invalid_and_duplicate_brands(self):
        """Test a complex mix of valid, invalid, duplicate, and blank brands."""
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': 'SONY'},
            {'brand': 'Samsung'},
            {'brand': '   '},
            {'brand': 'samsung'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Samsung'])

    def test_brand_with_internal_spaces_preserved(self):
        """Test that internal spaces within brand names are preserved."""
        products = [{'brand': 'New Balance'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_products_with_extra_keys(self):
        """Test that extra keys in product dictionaries do not affect result."""
        products = [
            {'brand': 'ExtraKeysBrand', 'price': 100, 'name': 'Widget'},
        ]
        result = get_all_brands(products)
        assert result == ['Extrakeysbrand']

    def test_no_duplicates_in_output(self):
        """Test that output list contains no duplicate entries."""
        products = [{'brand': 'Dup'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Dup']
        assert len(result) == len(set(result))