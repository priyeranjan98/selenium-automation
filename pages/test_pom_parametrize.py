import pytest
from selenium import webdriver
from pages.login_page import Loginpage
@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    try:
        browser.implicitly_wait(10)
        yield browser
    finally:
        browser.quit()
@pytest.mark.parametrize("username, password, expected", [
        ("standard_user", "secret_sauce", True),
        ("standard_user", "wrong_password", False),
        ("wrong_user", "secret_sauce", False)
        ])
def test_pom_parametrize(driver, username, password, expected):
        driver.get("https://www.saucedemo.com/")
        login_page = Loginpage(driver)
        login_page.login(username, password)
        actual = "inventory.html" in driver.current_url
        assert actual == expected