from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import List, Dict, Optional, Tuple, Union
import logging

from pages.base_page import BasePage


class ValidationHandler(BasePage):
    """
    Comprehensive validation handler for various error message patterns
    """

    def __init__(self, driver, timeout: int = 10):
        super().__init__(driver)
        self.driver = driver
        self.timeout = timeout
        self.logger = logging.getLogger(__name__)

        # Complete validation selectors list
        self.validation_selectors = [
            # Common CSS classes
            "[class*='text-danger']",
            "[class*='invalid-feedback']",
            "[class*='error']",
            "[class*='alert-danger']",
            "[class*='help-block']",
            "small.text-danger",
            "span.text-danger",
            "div.text-danger",
            # ARIA attributes
            "[aria-invalid='true']",
            "[role='alert']",
            # Bootstrap and other frameworks
            ".form-control.is-invalid",
            ".was-validated .form-control:invalid",
            # Material-UI
            ".Mui-error",
            # Custom error classes
            "[class*='validation-error']",
            "[class*='form-error']"
        ]

    def find_validation_messages(self, wait_for_visibility: bool = True) -> List[Dict]:
        """
        Find all validation messages using multiple selectors

        Args:
            wait_for_visibility: Whether to wait for elements to be visible

        Returns:
            List of dictionaries containing validation message details
        """
        validation_messages = []

        for selector in self.validation_selectors:
            try:
                if wait_for_visibility:
                    elements = WebDriverWait(self.driver, self.timeout).until(
                        EC.presence_of_all_elements_located((By.CSS_SELECTOR, selector))
                    )
                else:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)

                for element in elements:
                    if element.is_displayed() and element.text.strip():
                        validation_messages.append({
                            'element': element,
                            'text': element.text.strip(),
                            'selector': selector,
                            'tag_name': element.tag_name,
                            'classes': element.get_attribute('class'),
                            'aria_invalid': element.get_attribute('aria-invalid'),
                            'role': element.get_attribute('role')
                        })

            except (TimeoutException, NoSuchElementException):
                continue

        return validation_messages

    def wait_for_validation_message(self, expected_text: str = None,
                                    timeout: int = None) -> Optional[Dict]:
        """
        Wait for any validation message to appear

        Args:
            expected_text: Specific text to look for
            timeout: Custom timeout (uses instance timeout if None)

        Returns:
            Dictionary with validation message details or None
        """
        wait_timeout = timeout or self.timeout

        for selector in self.validation_selectors:
            try:
                element = WebDriverWait(self.driver, wait_timeout).until(
                    EC.visibility_of_element_located((By.CSS_SELECTOR, selector))
                )

                if expected_text:
                    if expected_text.lower() in element.text.lower():
                        return {
                            'element': element,
                            'text': element.text.strip(),
                            'selector': selector,
                            'matched_expected': True
                        }
                else:
                    return {
                        'element': element,
                        'text': element.text.strip(),
                        'selector': selector
                    }

            except TimeoutException:
                continue

        return None

    def validate_form_field(self, field_locator: Tuple, test_value: str,
                            expected_validation: str = None) -> Dict:
        """
        Test a specific form field and check for validation messages

        Args:
            field_locator: Tuple of (By.TYPE, locator_value)
            test_value: Value to input for testing
            expected_validation: Expected validation message

        Returns:
            Dictionary with validation results
        """
        try:
            # Find and interact with the field
            field = WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(field_locator)
            )

            field.clear()
            field.send_keys(test_value)

            # Trigger validation (common ways)
            field.send_keys("\t")  # Tab out
            # Or click elsewhere
            self.driver.find_element(By.TAG_NAME, "body").click()

            # Wait for validation message
            validation_msg = self.wait_for_validation_message(expected_validation, 3)

            return {
                'field_locator': field_locator,
                'test_value': test_value,
                'validation_found': validation_msg is not None,
                'validation_message': validation_msg,
                'field_aria_invalid': field.get_attribute('aria-invalid'),
                'field_classes': field.get_attribute('class')
            }

        except Exception as e:
            self.logger.error(f"Error validating field {field_locator}: {str(e)}")
            return {
                'field_locator': field_locator,
                'test_value': test_value,
                'validation_found': False,
                'error': str(e)
            }

    def validate_required_fields(self, field_locators: List[Tuple]) -> Dict:
        """
        Test multiple required fields by leaving them empty

        Args:
            field_locators: List of (By.TYPE, locator_value) tuples

        Returns:
            Dictionary with validation results for all fields
        """
        results = {}

        # Clear all fields first
        for locator in field_locators:
            try:
                field = self.driver.find_element(*locator)
                field.clear()
            except NoSuchElementException:
                continue

        # Try to submit or trigger validation
        try:
            submit_btn = self.driver.find_element(By.CSS_SELECTOR,
                                                  "[type='submit'], button[type='submit'], .submit-btn")
            submit_btn.click()
        except NoSuchElementException:
            # Alternative: tab through fields to trigger validation
            for locator in field_locators:
                try:
                    field = self.driver.find_element(*locator)
                    field.send_keys("\t")
                except NoSuchElementException:
                    continue

        # Check for validation messages
        validation_messages = self.find_validation_messages()

        return {
            'total_fields_tested': len(field_locators),
            'validation_messages_found': len(validation_messages),
            'validation_details': validation_messages,
            'all_validations_present': len(validation_messages) >= len(field_locators)
        }

    def assert_no_validation_errors(self):
        """
        Assert that no validation errors are present on the page
        """
        validation_messages = self.find_validation_messages(wait_for_visibility=False)

        if validation_messages:
            error_texts = [msg['text'] for msg in validation_messages]
            raise AssertionError(f"Unexpected validation errors found: {error_texts}")

    def assert_validation_message_present(self, expected_text: str, timeout: int = 5):
        """
        Assert that a specific validation message is present

        Args:
            expected_text: Text that should be present in validation message
            timeout: How long to wait for the message
        """
        validation_msg = self.wait_for_validation_message(expected_text, timeout)

        if not validation_msg:
            raise AssertionError(f"Expected validation message '{expected_text}' not found")

        return validation_msg

    def get_field_validation_state(self, field_locator: Tuple) -> Dict:
        """
        Get comprehensive validation state of a specific field

        Args:
            field_locator: Tuple of (By.TYPE, locator_value)

        Returns:
            Dictionary with field's validation state
        """
        try:
            field = self.driver.find_element(*field_locator)

            # Check various validation indicators
            aria_invalid = field.get_attribute('aria-invalid')
            field_classes = field.get_attribute('class') or ''

            # Look for associated error messages
            field_id = field.get_attribute('id')
            associated_errors = []

            if field_id:
                # Look for aria-describedby errors
                described_by = field.get_attribute('aria-describedby')
                if described_by:
                    try:
                        error_element = self.driver.find_element(By.ID, described_by)
                        if error_element.is_displayed():
                            associated_errors.append(error_element.text.strip())
                    except NoSuchElementException:
                        pass

            return {
                'field_valid': aria_invalid != 'true' and 'invalid' not in field_classes.lower(),
                'aria_invalid': aria_invalid,
                'classes': field_classes,
                'associated_errors': associated_errors,
                'has_validation_classes': any(cls in field_classes.lower()
                                              for cls in ['invalid', 'error', 'danger'])
            }

        except NoSuchElementException:
            return {'field_found': False}
