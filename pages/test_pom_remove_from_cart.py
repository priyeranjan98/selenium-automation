from selenium import webdriver
from pages.login_page import Loginpage
from pages.products_page import ProductsPage

def test_pom_remove_from_cart():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    try:
        driver.get("https://www.saucedemo.com/")
        login_page = Loginpage(driver)
        login_page.login("standard_user", "secret_sauce")
        products_page = ProductsPage(driver)
        products_page.add_to_cart()
        assert products_page.get_cart_count() == 1
        products_page.remove_from_cart()
        assert products_page.get_cart_count() == 0
    finally:
        driver.quit()

import pytest
from selenium import webdriver
from pages.login_page import Loginpage
from pages.products_page import ProductsPage


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    try:
        browser.implicitly_wait(10)
        yield browser
    finally:
        browser.quit()


def test_pom_remove_from_cart(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = Loginpage(driver)
    login_page.login("standard_user", "secret_sauce")
    products_page = ProductsPage(driver)
    products_page.add_to_cart()
    assert products_page.get_cart_count() == 1
    products_page.remove_from_cart()
    assert products_page.get_cart_count() == 0     