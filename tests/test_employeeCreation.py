# test_employee_creation.py
import pytest
from pages.EmployeeCreation_Page import EmployeeCreationPage


@pytest.mark.usefixtures("driver", "login")
class TestEmployeeCreation:
    def test_employee_creation(self, driver):
        page = EmployeeCreationPage(driver)
        # Just call it without passing self or driver again
        page.navigating_employee_list()
        page.fill_basic_details_from_excel()
        # page.fill_basic_details_with_faker()
        # page.fill_basic_details_from_excel_two()

