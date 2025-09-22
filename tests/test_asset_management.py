# test_employee_creation.py
import pytest

from pages.AssetManagementpage import AssetManagement_page
from pages.FAQ_page import FAQ_page
from pages.asset_categories_page import AssetCategoriesPage
from pages.asset_repair_page import Asset_repair_page


@pytest.mark.usefixtures("driver", "login")
class TestAssetManagement:

    def test_asset_management(self, driver):
        page =AssetManagement_page(driver)
        page.clickonAssestmanagmenttab()
        page.navigate_to_ALL_Assets()
        page.implementing_all_assets_create()
        page.implementing_all_assets_edit()
        page.implementing_asset_delete_restore()
        page.implementing_asset_delete_permanently()

#         catagories

    def test_asset_category(self, driver):
        page = AssetCategoriesPage(driver)
        page.clickonAssestmanagmenttab()
        page.navigate_to_Asset_categories()
        page.create_asset_category()
        page.edit_asset_category()
        page.delete_and_restore_asset_category()
        page.delete_asset_category_permanently()

    def test_asset_repair(self,driver):
        page = Asset_repair_page(driver)
        page.clickonAssestmanagmenttab()
        page.navigate_to_asset_repair_page()
        page.implementing_create_assest()
        page.implementing_edit_assest()
        page.implementing_asset_repair_delete_restore()
        page.implementing_asset_repair_delete_permanently()





