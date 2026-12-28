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
                    {'brand': 'BrAnDx'},
                ],
                ['Brandx'],
            ),
            # Mixed valid and invalid brands
            (
                [
                    {'brand': 'BrandY'},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'Brandy'},
                    {'brand': 'brandY '},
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
            # Brands with only one valid entry
            ([{'brand': 'SoloBrand'}], ['Solobrand']),
            # Brands with numbers and symbols
            (
                [
                    {'brand': 'Brand123'},
                    {'brand': 'brand123'},
                    {'brand': 'Brand!'},
                    {'brand': 'brand!'},
                ],
                ['Brand123', 'Brand!'],
            ),
            # Brands with mixed types (should ignore non-str)
            (
                [
                    {'brand': 123},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'ValidBrand'},
                ],
                ['Validbrand'],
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
            # Brands with all invalid types
            (
                [
                    {'brand': 123},
                    {'brand': []},
                    {'brand': {}},
                    {'brand': None},
                ],
                [],
            ),
            # Brands with multiple valid, mixed order
            (
                [
                    {'brand': 'Alpha'},
                    {'brand': 'beta'},
                    {'brand': 'ALPHA'},
                    {'brand': 'Beta'},
                    {'brand': 'gamma'},
                ],
                ['Alpha', 'Beta', 'Gamma'],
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
            {'brand': 'foo'},
            {'brand': 'bar'},
            {'brand': 'Foo'},
            {'brand': 'baz'},
            {'brand': 'BAR'},
            {'brand': 'qux'},
        ]
        expected = ['Foo', 'Bar', 'Baz', 'Qux']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_internal_whitespace_is_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': '  Brand Name  '},
            {'brand': 'BRAND NAME'},
        ]
        expected = ['Brand name']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_with_mixed_case_and_symbols(self):
        products = [
            {'brand': 'Brand-Name'},
            {'brand': 'brand-name'},
            {'brand': 'BRAND-NAME'},
            {'brand': 'Brand-Name!'},
        ]
        expected = ['Brand-name', 'Brand-name!']
        result = get_all_brands(products)
        assert result == expected

    def test_no_brand_key_in_any_product(self):
        products = [
            {'name': 'Product1'},
            {'id': 2},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_all_brands_are_duplicates_with_varied_cases(self):
        products = [
            {'brand': 'dupe'},
            {'brand': 'DUPE'},
            {'brand': 'Dupe'},
            {'brand': 'dupe '},
            {'brand': ' DUPE'},
        ]
        result = get_all_brands(products)
        assert result == ['Dupe']

    def test_brand_with_leading_and_trailing_whitespace(self):
        products = [
            {'brand': '  leading'},
            {'brand': 'trailing  '},
            {'brand': '  both  '},
            {'brand': 'leading'},
            {'brand': 'trailing'},
            {'brand': 'both'},
        ]
        expected = ['Leading', 'Trailing', 'Both']
        result = get_all_brands(products)
        assert result == expected