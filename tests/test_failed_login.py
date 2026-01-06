import pytest
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By


@pytest.mark.failure
def test_failed_login(driver):
    login = LoginPage(driver)
    login.login("locked_out_user", "secret_sauce")

    error = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert "Sorry, this user has been locked out" in error.text
