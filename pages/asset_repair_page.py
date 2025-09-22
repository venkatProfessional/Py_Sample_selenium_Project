from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class Asset_repair_page(BasePage):
    # Tabs
    asset_management_tab = (By.XPATH, "//div[@data-i18n='Assets']")
    asset_categories_tab = (By.XPATH, "//div[@data-i18n='Asset Categories']")
    asset_repairs = (By.XPATH, "//div[@data-i18n='Assets Repairs']")

    # Validate
    validate_msg = (By.XPATH, "//div[@id='flashMessageSuccess']")

    # Asset Repair Create Locators
    create_btn = (By.XPATH, "//a[normalize-space()='Create']")
    select_asset = (By.XPATH, "//select[@name='asset_id']")
    assign_to_user = (By.XPATH, "//select[@name='user_id']")
    repair_description = (By.XPATH, "//textarea[@name='description']")
    upload_repair_image = (By.XPATH, "//input[@name='image']")
    status = (By.XPATH, "//select[@name='status']")
    create_submit_btn = (By.XPATH, "//button[@type='submit']")
    empty_create_assert=(By.XPATH, "//h3[normalize-space()='No Asset Repair Details']")

    # Edit Asset Repair Locators
    edit_asset_icon = (By.XPATH, "//tbody/tr[1]/td[7]/a[1]/i[1]")
    edit_select_asset = (By.XPATH, "//select[@name='asset_id']")
    edit_assign_to_user = (By.XPATH, "//select[@name='user_id']")
    edit_repair_description = (By.XPATH, "//textarea[@name='description']")
    edit_upload_repair_image = (By.XPATH, "//input[@name='image']")
    edit_status = (By.XPATH, "//select[@name='status']")
    edit_submit_btn = (By.XPATH, "//button[@type='submit']")

    # ✅ DELETE Asset Category Locators
    repair_delete_icon = (By.XPATH, "//tbody/tr[1]/td[7]/form[1]/button[1]")
    repair_view_deleted = (By.XPATH, "//a[normalize-space()='View Deleted Repairs']")
    repair_no_deleted = (By.XPATH, "//h3[normalize-space()='No Trashed Asset Repair Details']")
    repair_restore_btn = (By.XPATH, "//button[normalize-space()='Restore']")
    repair_delete_permanently = (By.XPATH, "//button[normalize-space()='Delete Permanently']")
    repair_back = (By.XPATH, "//a[normalize-space()='Back to Asset Repairs']")


    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def clickonAssestmanagmenttab(self):
        self.wait_and_click(self.asset_management_tab)

    def navigate_to_asset_repair_page(self):
        print("navigating to asset repair page")
        self.wait_and_click(self.asset_repairs)

    def implementing_create_assest(self):
        print("Creating new asset repair record")
        self.wait_and_click(self.create_btn)
        self.robust_select_dropdown_option(self.select_asset, "Dell XPS 13", 2, 1)
        self.robust_select_dropdown_option(self.assign_to_user, "Kalaiyarasan", 2, 1)
        self.enter_text(self.repair_description, "Initial repair request")
        self.upload_file(
            self.upload_repair_image,
            r"C:\Users\Raja\PycharmProjects\Py_se_Hr_project_structure\data\Sample_images\S.png"
        )
        self.robust_select_dropdown_option(self.status, "Pending Repair", 2, 1)
        self.wait_and_click(self.create_submit_btn)
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Asset repair record added successfully.",
            timeout=2
        )

    def implementing_edit_assest(self):
        print("Editing asset repair record")
        self.wait_and_click(self.edit_asset_icon)

        # Re-select Asset (optional)
        self.robust_select_dropdown_option(self.edit_select_asset, "Dell XPS 13", 2, 1)

        # Update Assigned User
        self.robust_select_dropdown_option(self.edit_assign_to_user, "Raja", 2, 1)

        # Update Description
        self.enter_text(self.edit_repair_description, "Updated repair description")

        # Upload New Image (optional)
        try:
            self.upload_file(
                self.edit_upload_repair_image,
                r"C:\Users\Raja\PycharmProjects\Py_se_Hr_project_structure\data\Sample_images\S.png"
            )
        except:
            print("⚠️ Skipping image upload - no file path provided")

        # Change Status
        self.robust_select_dropdown_option(self.edit_status, "Under Repair", 2, 1)

        # Save Changes
        self.wait_and_click(self.edit_submit_btn)
        # Validate Success Message
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Asset repair request updated successfully.",
            timeout=2
        )


    def implementing_asset_repair_delete_restore(self):
        print("Implementing Asset Repair delete & restore")

        # Click delete button for first Asset Repair
        self.wait_and_click(self.repair_delete_icon)
        self.handle_alert()

        # View deleted Repairs
        self.wait_and_click(self.repair_view_deleted)
        self.wait_for_seconds()

        # Restore Repair
        self.wait_and_click(self.repair_restore_btn)
        self.handle_alert()
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Repair restored successfully.",
            timeout=2  # flash lasts only a few seconds
        )
        self.wait_for_seconds(4)

        # Navigate back to Repairs
        self.wait_and_click(self.repair_back)

    def implementing_asset_repair_delete_permanently(self):
        print("Implementing Asset Repair permanent delete")

        if self.is_element_visible(self.empty_create_assert, timeout=2):
            print("No deleted repairs found. Deleting one repair first...")
            self.implementing_create_assest()

        # Click delete button for first Asset Repair
        self.wait_and_click(self.repair_delete_icon)
        self.handle_alert()

        # View deleted Repairs
        self.wait_and_click(self.repair_view_deleted)
        self.wait_for_seconds()

        # If no deleted repairs are found, delete one first
        if self.is_element_visible(self.repair_no_deleted, timeout=2):
            print("No deleted repairs found. Deleting one repair first...")
            self.wait_and_click(self.repair_back)
            self.wait_and_click(self.repair_delete_icon)
            self.handle_alert()
            self.wait_and_click(self.repair_view_deleted)
            self.wait_for_seconds()

        # Permanently delete
        self.wait_and_click(self.repair_delete_permanently)
        self.handle_alert()

        # Validate success message
        self.assert_flash_message(
            self.validate_msg,
            expected_text="Repair permanently deleted.",
            timeout=2
        )
        self.wait_for_seconds(4)

        # Navigate back
        self.wait_and_click(self.repair_back)


