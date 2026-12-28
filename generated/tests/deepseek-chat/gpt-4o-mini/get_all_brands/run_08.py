from implementation import get_all_brands

def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert sorted(get_all_brands(products)) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_mixed_with_duplicates_and_blanks_case_insensitive():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_empty_input_list():
    assert get_all_brands([]) == []

def test_all_brands_none():
    products = [
        {'brand': None},
        {'brand': None},
    ]
    assert get_all_brands(products) == []

def test_all_brands_empty_string():
    products = [
        {'brand': ''},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_case_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName '},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_whitespace_trimming():
    products = [
        {'brand': ' brandname '},
        {'brand': 'brandname  '},
        {'brand': '  brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'Valid1'},
        {'brand': None},
        {'brand': 'Valid2'},
        {'brand': ''},
        {'brand': 'Valid3'},
    ]
    assert sorted(get_all_brands(products)) == ['Valid1', 'Valid2', 'Valid3']

def test_multiple_duplicates():
    products = [
        {'brand': 'Brand'},
        {'brand': 'Brand'},
        {'brand': 'brand'},
        {'brand': 'BRAND'},
    ]
    assert get_all_brands(products) == ['Brand']