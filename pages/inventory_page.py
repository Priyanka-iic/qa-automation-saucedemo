from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators for inventory
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def logo_is_displayed(self):
        logo = self.wait.until(
            EC.visibility_of_element_located(self.APP_LOGO)
        )
        return logo.is_displayed()

    def get_all_item_names(self):
        elements = self.wait.until(
            EC.presence_of_all_elements_located(self.ITEM_NAME)
        )
        return [e.text for e in elements]

    def logout(self):
        self.driver.find_element(*self.MENU_BUTTON).click()

        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_LINK)
        ).click()
