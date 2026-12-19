from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

def test_implicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By. ID, "user-name")
        username.send_keys("standrad_user")
        assert username.get_attribute("value") == "standrad_user"
    finally:
        driver.quit()

def test_explicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By. ID, "user-name")
        username.send_keys("standard_user")
        password = driver.find_element(By.ID, "password")
        password.send_keys("secret_sauce")
        wait = WebDriverWait(driver, 10)
        login_button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
        login_button.click()
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    finally:
        driver.quit()

def test_fluent_wait():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        wait = WebDriverWait(driver, 10, poll_frequency=2, ignored_exceptions=[NoSuchElementException])
        username = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
        username.send_keys("standard_user")
        assert username.get_attribute("value") == "standard_user"
    finally:
        driver.quit()