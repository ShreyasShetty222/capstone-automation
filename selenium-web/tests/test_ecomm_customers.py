import pytest
from utils.config import ECOM_BASE_URL
from utils.csv_loader import read_csv_dicts
from pages.ecomm_customers_page import EcommCustomersPage

customers = read_csv_dicts("tests/data/ecomm_customers.csv")

@pytest.mark.skip(reason="Fill real E-COM locators/URL in utils.config & ecomm_customers_page.py")
@pytest.mark.parametrize("row", customers)
def test_search_customer_by_email(driver, row):
    page = EcommCustomersPage(driver)
    page.open_customers(ECOM_BASE_URL)
    rows = page.search_by_email(row["Email"])
    assert any(row["Email"] in r.text for r in rows)

@pytest.mark.skip(reason="Fill real E-COM locators/URL in utils.config & ecomm_customers_page.py")
@pytest.mark.parametrize("row", customers[:1])
def test_add_customer(driver, row):
    page = EcommCustomersPage(driver)
    page.open_customers(ECOM_BASE_URL)
    page.add_customer(row["FirstName"], row["LastName"], row["Email"], row["City"])
    # TODO: assert toast/message
    assert True
