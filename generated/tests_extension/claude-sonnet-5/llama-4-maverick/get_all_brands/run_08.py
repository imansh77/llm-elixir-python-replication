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
        assert len(result) == 3

    def test_only_invalid_or_missing_brands(self):
        """Test with None and empty string brands only."""
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        """Test with case-insensitive duplicates plus blanks/None."""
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

    def test_single_valid_brand(self):
        """Test with a single valid brand entry."""
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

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

    def test_whitespace_is_stripped(self):
        """Test that leading/trailing whitespace is stripped from brand names."""
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_all_none_brands(self):
        """Test with all brand values as None."""
        products = [
            {'brand': None},
            {'brand': None},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        """Test with all brand values as empty strings."""
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_multiple_unique_brands_no_duplicates(self):
        """Test with multiple unique brands and no duplicates."""
        products = [
            {'brand': 'Apple'},
            {'brand': 'Samsung'},
            {'brand': 'Sony'},
            {'brand': 'LG'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Apple', 'Samsung', 'Sony', 'Lg'])

    def test_multi_word_brand_names(self):
        """Test title-casing behavior on multi-word brand names."""
        products = [
            {'brand': 'new balance'},
            {'brand': 'NEW BALANCE'},
        ]
        result = get_all_brands(products)
        assert result == ['New Balance']

    def test_result_is_list_type(self):
        """Ensure the return type is a list."""
        products = [{'brand': 'Puma'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_returns_empty_list_type_not_none(self):
        """Ensure empty result is a list, not None."""
        result = get_all_brands([])
        assert result == []
        assert isinstance(result, list)

    def test_missing_brand_key_uses_default(self):
        """Test that missing 'brand' key is handled gracefully via .get default."""
        products = [
            {'name': 'ProductWithoutBrandKey'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_large_number_of_products(self):
        """Test with a larger dataset to ensure correctness at scale."""
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        expected = {f'Brand{i}' for i in range(5)}
        assert set(result) == expected
        assert len(result) == 5

    def test_brand_with_only_whitespace(self):
        """Test that a brand consisting only of whitespace is filtered out."""
        products = [
            {'brand': '   '},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_numeric_like_brand_names(self):
        """Test brand names that contain numbers."""
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_special_characters_in_brand_names(self):
        """Test brand names containing special characters."""
        products = [
            {'brand': "o'brien"},
            {'brand': "O'Brien"},
        ]
        result = get_all_brands(products)
        assert len(result) == 1

    def test_single_character_brand(self):
        """Test with a single character brand name."""
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_mixed_valid_and_invalid_across_many_products(self):
        """Test a realistic mixed dataset."""
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': 'sony'},
            {'brand': ''},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Samsung'])