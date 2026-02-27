import pytest
from pages.orangehrm.login_page import LoginPage


@pytest.mark.ui
def test_valid_login(driver):
    """
    Test: Verify user can login with valid credentials.
     Flow:
     1. Open login page (already opened by driver fixture)
     2. Perform login
     3. Verify dashboard is displayed
     """
    login_page = LoginPage(driver)

    login_page.login("Admin","admin123")

    assert login_page.is_dashboard_displayed(),"Dashboard not displayed"
    assert "dashboard" in driver.current_url.lower(), "URL did not navigate to dashboard"
