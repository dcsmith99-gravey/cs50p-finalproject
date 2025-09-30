import pytest
from project import add_header_if_needed, check_website, check_price

def test_add_header_if_needed(tmp_path):
    path = tmp_path / "restaurants.csv"
    add_header_if_needed(path)
    with open(path, encoding="utf-8") as f:
        first_line = f.readline().strip()
    assert first_line == "name,price,website"

def test_check_website():
    assert check_website("test.com") == "https://www.test.com"
    assert check_website("www.testing.com") == "https://www.testing.com"
    assert check_website("http://testsite.com") == "https://www.testsite.com"
    assert check_website("q") is None
    assert check_website(" Q ") is None

def test_check_price():
    assert check_price("$") == "$"
    assert check_price("$$") == "$$"
    assert check_price("$$$") == "$$$"
    assert check_price(" $$$ ") == "$$$"
    assert check_price("q") is None
    assert check_price(" Q ") is None
    with pytest.raises(ValueError):
        check_price("test")





