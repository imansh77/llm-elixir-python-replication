# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    @pytest.mark.parametrize(
        "products,expected",
        [
            # Empty input list
            ([], []),
            # Only invalid brands (None and empty string)
            ([{'brand': None}, {'brand': ''}], []),
            # Only whitespace brands
            ([{'brand': '   '}, {'brand': '\t'}, {'brand': '\n'}], []),
            # All valid, unique brands
            (
                [
                    {'brand': 'BrandA'},
                    {'brand': 'BrandB'},
                    {'brand': 'BrandC'},
                ],
                ['Branda', 'Brandb', 'Brandc'],
            ),
            # Duplicates with different cases and whitespace
            (
                [
                    {'brand': 'BrandX'},
                    {'brand': 'brandx'},
                    {'brand': ' BRANDX '},
                    {'brand': 'BrandX '},
                ],
                ['Brandx'],
            ),
            # Mixed valid and invalid brands
            (
                [
                    {'brand': 'BrandY'},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'brandY'},
                    {'brand': '  '},
                ],
                ['Brandy'],
            ),
            # Brands with leading/trailing whitespace
            (
                [
                    {'brand': '  BrandZ'},
                    {'brand': 'BrandZ  '},
                    {'brand': '  brandz  '},
                ],
                ['Brandz'],
            ),
            # Brands with mixed case and internal spaces
            (
                [
                    {'brand': 'Brand Name'},
                    {'brand': 'brand name'},
                    {'brand': ' BRAND NAME '},
                ],
                ['Brand name'],
            ),
            # Brands with numbers and symbols
            (
                [
                    {'brand': 'Brand123'},
                    {'brand': 'brand123'},
                    {'brand': 'Brand!@#'},
                    {'brand': 'brand!@#'},
                ],
                ['Brand123', 'Brand!@#'],
            ),
            # Brands with only one valid entry
            (
                [
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'UniqueBrand'},
                ],
                ['Uniquebrand'],
            ),
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandA'},
                    {},
                    {'brand': None},
                ],
                ['Branda'],
            ),
            # Brands with non-string types (should be ignored)
            (
                [
                    {'brand': 123},
                    {'brand': ['Brand']},
                    {'brand': {'name': 'Brand'}},
                    {'brand': 'BrandValid'},
                ],
                ['Brandvalid'],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == expected

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},  # duplicate, should not appear again
            {'brand': 'BrandC'},
            {'brand': 'brandb'},  # duplicate, should not appear again
        ]
        expected = ['Branda', 'Brandb', 'Brandc']
        result = get_all_brands(products)
        assert result == expected

    def test_all_invalid_brands_returns_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': '\n'},
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_internal_whitespace_preserved(self):
        products = [
            {'brand': 'Brand   Name'},
            {'brand': 'brand   name'},
            {'brand': ' BRAND   NAME '},
        ]
        expected = ['Brand   name']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_capitalization(self):
        products = [
            {'brand': 'bRANDx'},
            {'brand': 'BrandX'},
            {'brand': 'BRANDX'},
        ]
        # Only the first occurrence's capitalization is used, but always .capitalize()
        expected = ['Brandx']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_unicode_and_accents(self):
        products = [
            {'brand': 'café'},
            {'brand': 'CAFÉ'},
            {'brand': ' Café '},
        ]
        expected = ['Café']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_leading_trailing_tabs_and_newlines(self):
        products = [
            {'brand': '\tBrandTab\n'},
            {'brand': 'brandtab'},
        ]
        expected = ['Brandtab']
        result = get_all_brands(products)
        assert result == expected