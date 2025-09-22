from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from utils.config_reader import read_config


def before_all(context):
    # Load YAML configuration
    context.config = read_config()

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    prefs = {"profile.default_content_setting_values.notifications": 2}
    options.add_experimental_option("prefs", prefs)

    # Initialize driver
    context.driver = webdriver.Chrome(options=options)
    context.driver.implicitly_wait(10)

    # Read values from YAML
    base_url = context.config["base_url"]
    username = context.config["username"]
    password = context.config["password"]

    # Open URL and login
    context.driver.get(base_url)
    login_page = LoginPage(context.driver)
    login_page.login(username, password)


def after_all(context):
    if hasattr(context, "driver"):
        context.driver.quit()


def remove_debug_bar(driver):
    """Remove PHP debug bar if present"""
    try:
        WebDriverWait(driver, 2).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".phpdebugbar"))
        )
        driver.execute_script("""
            let bar = document.querySelector('.phpdebugbar');
            if (bar) bar.remove();
            let resize = document.querySelector('.phpdebugbar-resize-handle');
            if (resize) resize.remove();
        """)
    except Exception:
        pass
