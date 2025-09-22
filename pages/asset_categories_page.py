from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AssetCategoriesPage(BasePage):
    asset_management_tab = (By.XPATH, "//div[@data-i18n='Assets']")
    asset_categories_tab = (By.XPATH, "//div[@data-i18n='Asset Categories']")
    # ✅ ADD Asset Category Locators
    categories_add_asset_category = (By.XPATH, "//a[normalize-space()='Add Asset Category']")
    categories_add_category_name = (By.XPATH, "//input[@name='name']")
    categories_add_description = (By.XPATH, "//textarea[@name='description']")
    categories_add_save_category = (By.XPATH, "//button[normalize-space()='Save']")

    # ✅ EDIT Asset Category Locators
    categories_edit_asset_category_icon = (By.XPATH, "//tbody/tr[1]/td[5]/a[1]/i[1]")
    categories_edit_category_name = (By.XPATH, "//input[@name='name']")
    categories_edit_description = (By.XPATH, "//textarea[@name='description']")
    categories_edit_save_category = (By.XPATH, "//span[normalize-space()='Submit']")

    # ✅ DELETE Asset Category Locators
    categories_delete_icon = (By.XPATH, "//tbody/tr[1]/td[5]/form[1]/button[1]/i[1]")
    categories_view_deleted = (By.XPATH, "//a[normalize-space()='View Deleted Categories']")
    categories_no_deleted = (By.XPATH, "//h3[normalize-space()='No Categories Found']")
    categories_restore_btn = (By.XPATH, "//a[normalize-space()='Restore']")
    categories_delete_permanently = (By.XPATH, "//button[normalize-space()='Delete Permanently']")
    categories_back = (By.XPATH, "//a[normalize-space()='Back']")

    validate_msg = (By.XPATH, "//div[@id='flashMessageSuccess']")

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver


    def clickonAssestmanagmenttab(self):
        self.wait_and_click(self.asset_management_tab)

    def navigate_to_Asset_categories(self):
        self.wait_and_click(self.asset_categories_tab)


    def create_asset_category(self):
        print("Creating new asset category")
        self.wait_and_click(self.categories_add_asset_category)

        # ✅ Dynamically generate category name
        category_name = self.get_next_incremental_value(
            folder_path="data/JSONFILES",
            file_name="asset_categories.json",
            key="laptop_category",
            prefix="Laptops-",
            start=1000
        )
        self.enter_text(self.categories_add_category_name, category_name)
        self.enter_text(self.categories_add_description, f"Category for {category_name}")

        self.wait_and_click(self.categories_add_save_category)
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Category created successfully.",
            timeout=2
        )
        self.wait_for_seconds(6)

    def edit_asset_category(self):
        print("Editing asset category")
        self.wait_and_click(self.categories_edit_asset_category_icon)

        updated_category_name = self.get_next_incremental_value(
            folder_path="data/JSONFILES",
            file_name="asset_categories.json",
            key="laptop_category",
            prefix="Laptops-Updated-",
            start=1000
        )
        self.enter_text(self.categories_edit_category_name, updated_category_name)
        self.enter_text(self.categories_edit_description, f"Updated description for {updated_category_name}")

        self.wait_and_click(self.categories_edit_save_category)
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Category updated successfully.",
            timeout=2
        )
        self.wait_for_seconds(6)

    def delete_and_restore_asset_category(self):
        print("Implementing asset category delete & restore")

        self.wait_and_click(self.categories_view_deleted)
        self.wait_for_seconds()

        if self.is_element_visible(self.categories_no_deleted, timeout=2):
            print("No deleted categories found. Deleting one category first...")
            self.wait_and_click(self.categories_back)
            self.wait_and_click(self.categories_delete_icon)
            self.handle_alert()
            self.wait_and_click(self.categories_view_deleted)
            self.wait_for_seconds()

        self.wait_and_click(self.categories_restore_btn)
        self.wait_for_seconds(4)

        self.wait_and_click(self.categories_back)

    def delete_asset_category_permanently(self):
        print("Implementing asset category permanent delete")

        self.wait_and_click(self.categories_delete_icon)
        self.handle_alert()

        self.wait_and_click(self.categories_view_deleted)

        if self.is_element_visible(self.categories_no_deleted, timeout=2):
            print("No deleted categories found. Deleting one category first...")
            self.wait_and_click(self.categories_back)
            self.wait_and_click(self.categories_delete_icon)
            self.handle_alert()
            self.wait_and_click(self.categories_view_deleted)
            self.wait_for_seconds()

        self.wait_and_click(self.categories_delete_permanently)
        self.handle_alert()

        self.wait_for_seconds(4)
        self.wait_and_click(self.categories_back)
