# login_page.py

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (By.NAME, "email")        # Update if needed
    PASSWORD = (By.NAME, "passwords") # Update if needed
    LOGIN_BTN = (By.XPATH, "//button[text()='Login']")

    def load(self, url):
        """Open the login page."""
        self.driver.get(url)

    def login(self, username, password):
        """Enter username and password, then click login."""
        self.enter_text(self.EMAIL, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def validate_login_fields(self, test_cases, locator=None):
        """Validate login fields using BasePage's generic validation."""
        self.validate_fields_with_data(test_cases, self.login, locator)
