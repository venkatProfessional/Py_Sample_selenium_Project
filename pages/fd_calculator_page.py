from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException

from pages.base_page import BasePage


class FdCalculatorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html"

    # Locators
    PRINCIPAL = (By.ID, "principal")
    RATE = (By.ID, "interest")
    TENURE = (By.ID, "tenure")
    TENURE_PERIOD = (By.ID, "tenurePeriod")
    FREQUENCY = (By.ID, "frequency")
    CALCULATE_BTN = (By.XPATH, "//img[@src='https://images.moneycontrol.com/images/mf_revamp/btn_calcutate.gif']")
    CLEAR_BTN = (By.XPATH, "//img[@class='PL5']")
    RESULT = (By.ID, "resp_matval")

    # Methods
    def open(self):
        self.driver.get(self.url)

    def set_principal(self, value):
        el = self.driver.find_element(*self.PRINCIPAL)
        el.clear()
        el.send_keys(str(value))

    def set_rate(self, value):
        el = self.driver.find_element(*self.RATE)
        el.clear()
        el.send_keys(str(value))

    def set_tenure(self, value):
        el = self.driver.find_element(*self.TENURE)
        el.clear()
        el.send_keys(str(value))

    def select_tenure_period(self, value):
        select_year = Select(self.driver.find_element(*self.TENURE_PERIOD))
        options = [opt.text.strip().lower() for opt in select_year.options]

        # ✅ Normalize Excel input
        normalized_value = str(value).strip().lower()
        if normalized_value.endswith("s"):
            normalized_value = normalized_value[:-1]  # remove plural 's'

        # ✅ Map Excel words to dropdown values
        mapping = {
            "month": "month(s)",
            "months": "month(s)",
            "year": "year(s)",
            "years": "year(s)",
            "day": "day(s)",
            "days": "day(s)"
        }
        mapped_value = mapping.get(normalized_value, normalized_value)

        if mapped_value not in options:
            print(f"Error: Invalid tenure period '{value}' not in {options}")
            return False

        select_year.select_by_visible_text(mapped_value)
        return True

    def select_frequency(self, value):
        select_freq = Select(self.driver.find_element(*self.FREQUENCY))
        options = [opt.text.strip() for opt in select_freq.options]
        if value not in options:
            return False
        select_freq.select_by_visible_text(value)
        return True

    def click_calculate(self):
        try:
            self.driver.find_element(*self.CALCULATE_BTN).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("document.querySelector('.wzrk-overlay')?.remove();")
            self.driver.execute_script("document.querySelector('.wzrk-modal')?.remove();")
            self.driver.find_element(*self.CALCULATE_BTN).click()

    def click_clear(self):
        self.driver.find_element(*self.CLEAR_BTN).click()

    def get_result(self):
        return self.driver.find_element(*self.RESULT).text.replace(",", "").strip()

    def close_popup_if_exists(self):
        try:
            close_btn = self.driver.find_element(By.CLASS_NAME, "wzrk-close")
            close_btn.click()
        except NoSuchElementException:
            pass
