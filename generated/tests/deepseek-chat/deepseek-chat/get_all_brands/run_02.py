import pytest
from implementation import get_all_brands


@pytest.fixture
def empty_product_list():
    return []


@pytest.fixture
def single_product_list():
    return [{"brand": "Brandname1"}]


@pytest.fixture
def multiple_products_list():
    return [
        {"brand": "Brandname1"},
        {"brand": "Brandname2"},
        {"brand": "Brandname3"},
    ]


@pytest.fixture
def mixed_products_list():
    return [
        {"brand": "Brandname1"},
        {"brand": "BrAnDnAmE1"},
        {"brand": "brandname1"},
        {"brand": None},
        {"brand": ""},
    ]


@pytest.fixture
def invalid_products_list():
    return [
        {"brand": None},
        {"brand": ""},
    ]


@pytest.fixture
def mixed_case_products_list():
    return [
        {"brand": "bRaNdNaMe"},
        {"brand": "BRANDNAME"},
        {"brand": "brandname"},
    ]


@pytest.fixture
def whitespace_in_brands():
    return [
        {"brand": "  brandname1  "},
        {"brand": "brandname2  "},
        {"brand": "  brandname3"},
    ]


class TestGetAllBrands:
    def test_empty_product_list(self, empty_product_list):
        assert get_all_brands(empty_product_list) == []

    def test_single_product(self, single_product_list):
        assert get_all_brands(single_product_list) == ["Brandname1"]

    def test_multiple_products(self, multiple_products_list):
        assert get_all_brands(multiple_products_list) == [
            "Brandname1",
            "Brandname2",
            "Brandname3",
        ]

    def test_mixed_products(self, mixed_products_list):
        assert get_all_brands(mixed_products_list) == ["Brandname1"]

    def test_invalid_products(self, invalid_products_list):
        assert get_all_brands(invalid_products_list) == []

    def test_case_insensitivity(self, mixed_case_products_list):
        assert get_all_brands(mixed_case_products_list) == ["Brandname"]

    def test_whitespace_handling(self, whitespace_in_brands):
        assert get_all_brands(whitespace_in_brands) == [
            "Brandname1",
            "Brandname2",
            "Brandname3",
        ]

    def test_no_brand_key(self):
        products = [{"name": "Product 1"}, {"name": "Product 2"}]
        assert get_all_brands(products) == []