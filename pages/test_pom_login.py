from selenium import webdriver
from pages.login_page import Loginpage

def test_pom_login():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    try:
        driver.get("https://www.saucedemo.com/")
        login_page = Loginpage(driver)
        login_page.login("standard_user", "secret_sauce")
        assert "inventory.html" in driver.current_url
    finally:
     driver.quit()

