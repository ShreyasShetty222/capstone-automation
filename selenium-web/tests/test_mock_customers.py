from pathlib import Path
from pages.mock_customers_page import MockCustomersPage

def test_mock_customers_search_by_email(driver):
    page = MockCustomersPage(driver)
    page.open(Path.cwd().parent)  # project root (capstone-1)
    rows = page.search_by_email("emma.smith@example.com")
    assert any("emma.smith@example.com" in r.text for r in rows)

def test_mock_customers_add_customer(driver):
    page = MockCustomersPage(driver)
    page.open(Path.cwd().parent)
    page.add_customer("Auto", "User", "auto.user@example.com", "Delhi")
    rows = page.rows()
    assert any("auto.user@example.com" in r.text for r in rows)
