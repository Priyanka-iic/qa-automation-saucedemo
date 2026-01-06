import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.mark.extraction
def test_extract_inventory_data(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    names = inventory.get_all_item_names()

    with open("inventory_data.txt", "w") as f:
        f.write("\n".join(names))

    inventory.logout()

    assert "saucedemo" in driver.current_url
