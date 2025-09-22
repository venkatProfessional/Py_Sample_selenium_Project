import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


@pytest.mark.usefixtures("driver")
class TestLoginPage:

    @allure.story("Verify login page loads and login works")
    def test_login_page_valid(self, driver):
        """
        Test valid login flow and verify user lands on the dashboard/home page.
        """
        login_page = LoginPage(driver)
        login_page.load("https://smiligencehr.itsfortesza.com")
        login_page.login("admin@gmail.com", "Welcome@l1")

        with allure.step("Verify user navigated to dashboard"):
            assert "dashboard" in driver.current_url.lower(), \
                "Login failed - did not navigate to dashboard page"

    @allure.story("Verify login validation messages using data-driven dictionary")
    def test_login_page_invalid(self, driver):
        """
        Test multiple invalid login scenarios using a dictionary for data-driven validation.
        """

        test_cases = {
            # Empty fields
            "": ("", "The email field is required."),
            "test@example.com": ("", "The password field is required."),
            "testexample.com": ("Password123!", "The email must be a valid email address."),
            "test@": ("Password123!", "The email must be a valid email address."),
            "@example.com": ("Password123!", "The email must be a valid email address."),
            "test@@example.com": ("Password123!", "The email must be a valid email address."),
            "admin' OR 1=1 --": ("wrongpass", "The email must be a valid email address."),
            "<script>alert('xss')</script>": ("pass123", "The email must be a valid email address."),

        }

        login_page = LoginPage(driver)
        login_page.load("https://smiligencehr.itsfortesza.com")

        login_page.validate_login_fields(test_cases)


