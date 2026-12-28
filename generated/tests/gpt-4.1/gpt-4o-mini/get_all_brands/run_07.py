# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    @pytest.mark.parametrize(
        "products,expected",
        [
            # Normal case with valid brands
            (
                [
                    {'brand': 'Brandname1'},
                    {'brand': 'Brandname2'},
                    {'brand': 'Brandname3'},
                ],
                ['Brandname1', 'Brandname2', 'Brandname3'],
            ),
            # Only invalid or missing brands
            (
                [
                    {'brand': None},
                    {'brand': ''},
                ],
                [],
            ),
            # Mixed with duplicates and blanks
            (
                [
                    {'brand': 'Brandname'},
                    {'brand': 'BrAnDNAme '},
                    {'brand': 'Brandname'},
                    {'brand': None},
                    {'brand': ''},
                ],
                ['Brandname'],
            ),
            # All brands are None
            (
                [
                    {'brand': None},
                    {'brand': None},
                ],
                [],
            ),
            # All brands are empty strings
            (
                [
                    {'brand': ''},
                    {'brand': '   '},
                ],
                [],
            ),
            # Empty input list
            (
                [],
                [],
            ),
            # Brands with leading/trailing whitespace
            (
                [
                    {'brand': '  brandA  '},
                    {'brand': 'BrandB'},
                    {'brand': '  brandb'},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with different cases and whitespace
            (
                [
                    {'brand': 'apple'},
                    {'brand': 'Apple '},
                    {'brand': 'APPLE'},
                    {'brand': ' aPPle'},
                ],
                ['Apple'],
            ),
            # Brands with mixed valid and invalid entries
            (
                [
                    {'brand': 'Sony'},
                    {'brand': None},
                    {'brand': 'sony'},
                    {'brand': ''},
                    {'brand': 'SONY'},
                    {'brand': 'Samsung'},
                ],
                ['Sony', 'Samsung'],
            ),
            # Brands with numbers and special characters
            (
                [
                    {'brand': 'brand123'},
                    {'brand': 'Brand123'},
                    {'brand': 'brand!@#'},
                    {'brand': 'BRAND!@#'},
                ],
                ['Brand123', 'Brand!@#'],
            ),
            # Brands with only whitespace
            (
                [
                    {'brand': '   '},
                    {'brand': '\t'},
                    {'brand': '\n'},
                ],
                [],
            ),
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandX'},
                    {},
                ],
                ['Brandx'],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        # Since the output order is not guaranteed, compare as sets
        assert set(result) == set(expected)
        # Ensure all brands are capitalized
        for brand in result:
            assert brand == brand.capitalize()
            assert brand != ''
            assert brand is not None

    def test_get_all_brands_preserves_uniqueness_and_case_insensitivity(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'nIkE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike'] or result == ['Nike']  # Only one unique, capitalized

    def test_get_all_brands_with_non_string_brand(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_get_all_brands_with_multiple_missing_brand_keys(self):
        products = [
            {'name': 'Product1'},
            {'name': 'Product2'},
            {'brand': 'BrandY'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandy']

    def test_get_all_brands_output_is_list(self):
        products = [{'brand': 'TestBrand'}]
        result = get_all_brands(products)
        assert isinstance(result, list)