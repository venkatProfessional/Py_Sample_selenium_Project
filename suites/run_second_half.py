import pytest
import os
import webbrowser
from datetime import datetime
import subprocess

def test_full_regression_suite():
    """
    Master suite to run selected tests and generate individual Allure report
    with unique run folder (keeps old reports safe).
    """
    # Create unique folder name with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    allure_dir = f"reports/allure-results/full_regression_suite_{timestamp}"
    os.makedirs(allure_dir, exist_ok=True)

    pytest.main([
        "tests/test_asset_management.py",
        # "tests/test_faq_page.py",
        f"--alluredir={allure_dir}",
        "--html=reports/full_regression_report.html",
        "--self-contained-html",
        "--capture=tee-sys",
        "--tb=short",
        "-v"
    ])

    # Generate unique allure report folder
    report_html = f"reports/allure-report/full_regression_suite_{timestamp}"
    os.makedirs(report_html, exist_ok=True)

    # Generate allure report for this specific run
    subprocess.run(f"allure generate {allure_dir} -o {report_html} --clean", shell=True)

    # Open the report
    index_path = os.path.abspath(f"{report_html}/index.html")
    webbrowser.open(f"file:///{index_path}")
