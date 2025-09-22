from behave import given, when, then
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage

@given('I open the login page "{url}"')
def step_open_login_page(context, url):
    context.login_page = LoginPage(context.driver)
    context.login_page.load(url)

@when('I login with "{username}" and "{password}"')
def step_login(context, username, password):
    # Handle empty strings
    username = username if username != '""' else ""
    password = password if password != '""' else ""
    context.login_page.login(username, password)

@then('I should see "{expected_message}"')
def step_verify_message(context, expected_message):
    driver = context.driver
    if expected_message.lower() == "dashboard":
        # For successful login, check URL contains dashboard
        assert "dashboard" in driver.current_url.lower(), "Login failed - dashboard not reached"
    else:
        # For invalid login, check error message
        error_locator = (By.ID, "message")  # Update locator according to your app
        actual_message = context.login_page.get_error_message()
        assert actual_message == expected_message, f"Expected: {expected_message}, Got: {actual_message}"
