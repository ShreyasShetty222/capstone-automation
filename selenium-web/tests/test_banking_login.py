import pytest
from pages.login_herokuapp import HerokuLoginPage
from utils.config import BANK_LOGIN_URL
from utils.csv_loader import read_csv_dicts

cases = read_csv_dicts("tests/data/bank_logins.csv")

@pytest.mark.parametrize("row", cases)
def test_bank_login(driver, row):
    page = HerokuLoginPage(driver)
    flash = page.open_and_login(BANK_LOGIN_URL, row["username"], row["password"])
    if row["expect_success"].lower() == "true":
        assert "You logged into a secure area!" in flash
    else:
        assert "Your username is invalid!" in flash or "Your password is invalid!" in flash
