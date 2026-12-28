# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    @pytest.mark.parametrize(
        "products,expected",
        [
            # Normal case: distinct brands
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
                    {'brand': 'BRANDA'},
                    {'brand': 'brandb'},
                    {'brand': '  BRANDb '},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with mixed case and duplicates
            (
                [
                    {'brand': 'sony'},
                    {'brand': 'SONY'},
                    {'brand': 'Sony'},
                    {'brand': 'SoNy'},
                ],
                ['Sony'],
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
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandX'},
                    {},
                    {'brand': None},
                ],
                ['Brandx'],
            ),
            # Brands with non-string types (should be ignored)
            (
                [
                    {'brand': 123},
                    {'brand': ['BrandY']},
                    {'brand': {'name': 'BrandZ'}},
                    {'brand': 'BrandY'},
                ],
                ['Brandy'],
            ),
            # Brands with all possible invalid types
            (
                [
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 0},
                    {'brand': []},
                    {'brand': {}},
                ],
                [],
            ),
            # Brands with multiple valid and invalid entries
            (
                [
                    {'brand': 'apple'},
                    {'brand': None},
                    {'brand': 'APPLE '},
                    {'brand': ''},
                    {'brand': 'Samsung'},
                    {'brand': 'samsung'},
                    {'brand': '  '},
                    {'brand': 'Google'},
                ],
                ['Apple', 'Samsung', 'Google'],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == expected

    def test_order_of_first_appearance_is_preserved(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'Samsung'},
            {'brand': 'APPLE'},
            {'brand': 'samsung'},
            {'brand': 'Google'},
            {'brand': 'google'},
        ]
        expected = ['Apple', 'Samsung', 'Google']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_key_missing_in_some_products(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {'brand': None},
            {},
            {'brand': 'BrandB'},
        ]
        expected = ['Branda', 'Brandb']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_internal_whitespace_is_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': 'BRAND NAME'},
        ]
        expected = ['Brand name']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_leading_and_trailing_whitespace(self):
        products = [
            {'brand': '  brandA'},
            {'brand': 'brandA  '},
            {'brand': '  brandA  '},
        ]
        expected = ['Branda']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_unicode_and_accents(self):
        products = [
            {'brand': 'café'},
            {'brand': 'CAFÉ'},
            {'brand': 'Café '},
        ]
        expected = ['Café']
        result = get_all_brands(products)
        assert result == expected