from selenium import webdriver
from selenium.webdriver.common.by import By

def test_login_page_elements():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By. ID, "user-name")
        password = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        assert username.is_displayed() == True
        assert password.is_displayed() == True
        assert login_button.is_enabled() == True
    finally:
        driver.quit()