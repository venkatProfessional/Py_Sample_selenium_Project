import os
import time
import pytest
from selenium import webdriver
from pages.fd_calculator_page import FdCalculatorPage
from utils import excel_handler as XL

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file = os.path.join(BASE_DIR, "data", "Exceldatas", "data.xlsx")

@pytest.mark.parametrize("sheet_name", ["Sheet1"])
def test_fd_calculator(sheet_name):
    driver = webdriver.Chrome()
    page = FdCalculatorPage(driver)

    page.open()
    time.sleep(2)

    rows = XL.getRowCount(file, sheet_name)

    for r in range(2, rows + 1):
        principal = XL.readData(file, sheet_name, r, 1)
        rate = XL.readData(file, sheet_name, r, 2)
        period1 = XL.readData(file, sheet_name, r, 3)
        period2 = str(XL.readData(file, sheet_name, r, 4)).strip()
        frequency = str(XL.readData(file, sheet_name, r, 5)).strip()
        expected = XL.readData(file, sheet_name, r, 6)

        print(f"\n--- Row {r} ---")
        print(f"Principal: {principal}, Rate: {rate}, Period: {period1}, Period2: {period2}, Frequency: {frequency}, Expected: {expected}")

        # Skip if missing
        if None in [principal, rate, period1, period2, frequency, expected]:
            print(f"⚠️ Row {r}: Skipped - Missing Data")
            XL.writeData(file, sheet_name, r, 8, "Skipped - Missing Data")
            XL.fillRedColor(file, sheet_name, r, 8)
            continue

        page.set_principal(principal)
        page.set_rate(rate)
        page.set_tenure(period1)

        if not page.select_tenure_period(period2):
            print(f"❌ Row {r}: Skipped - Invalid Period")
            XL.writeData(file, sheet_name, r, 8, "Skipped - Invalid Period")
            XL.fillRedColor(file, sheet_name, r, 8)
            continue

        if not page.select_frequency(frequency):
            print(f"❌ Row {r}: Skipped - Invalid Frequency")
            XL.writeData(file, sheet_name, r, 8, "Skipped - Invalid Frequency")
            XL.fillRedColor(file, sheet_name, r, 8)
            continue

        page.close_popup_if_exists()
        page.click_calculate()
        time.sleep(2)

        actual = page.get_result()
        print(f"🔎 Calculated Actual Result: {actual}")

        try:
            # Convert both to float for comparison
            expected_value = float(expected)
            actual_value = float(actual)

            # Assert will make pytest mark this as failed if mismatch
            assert expected_value == actual_value, f"Row {r}: Expected {expected_value}, but got {actual_value}"

            print(f"✅ Row {r}: Test Passed")
            XL.writeData(file, sheet_name, r, 7, "actual_value")
            XL.writeData(file, sheet_name, r, 8, "Passed")
            XL.fillGreenColor(file, sheet_name, r, 8)

        except AssertionError as e:
            print(f"❌ {e}")
            XL.writeData(file, sheet_name, r, 8, "Failed")
            XL.fillRedColor(file, sheet_name, r, 8)
            pytest.fail(str(e))  # ⬅️ Force pytest to mark test as FAILED

        except ValueError:
            print(f"⚠️ Row {r}: Value Error comparing Expected vs Actual")
            XL.writeData(file, sheet_name, r, 8, "Error")
            XL.fillRedColor(file, sheet_name, r, 8)
            pytest.fail(f"Row {r}: Could not compare values (Invalid data type)")

        page.click_clear()
        time.sleep(1)

    driver.quit()
