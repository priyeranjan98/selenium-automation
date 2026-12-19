from selenium import webdriver
from selenium.webdriver.common.by import By

def test_enter_username():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")
        assert username.get_attribute("value") == "standard_user"
    finally:
        driver.quit()

def test_successful_login():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")
        password = driver.find_element(By. ID, "password")
        password.send_keys("secret_sauce")
        login_button = driver.find_element(By.ID, "login-button")
        login_button.click()
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    finally:
        driver.quit() 

def test_invalid_password():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")
        password = driver.find_element(By.ID, "password")
        password.send_keys("wrong_password")
        login_button = driver.find_element(By.ID, "login-button")
        login_button.click()
        error = driver.find_element(By. CLASS_NAME, "error-message-container")
        assert "Username and password do not match" in error.text
    finally:
        driver.quit()   

def test_password_by_name():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        password = driver.find_element(By.NAME, "password")
        password.send_keys("secret_sauce")
        assert password.get_attribute("value") == "secret_sauce"
    finally:
        driver.quit()

def test_login_by_xpath():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.XPATH, "//input[@id='user-name']")
        username.send_keys("standard_user")
        password = driver.find_element(By.XPATH, "//input[@name='password']")
        password.send_keys("secret_sauce")
        login_button = driver.find_element(By.XPATH, "//input[@value='Login']")
        login_button.click()
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    finally:
        driver.quit() 

def test_xpath_contains():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.XPATH, "//input[contains(@id, 'user')]")
        username.send_keys("standard_user")
        assert username.get_attribute("value") == "standard_user"
    finally:
        driver.quit()

def test_login_by_css():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By. CSS_SELECTOR, "#user-name")
        username.send_keys("standard_user")
        password = driver.find_element(By. CSS_SELECTOR, "input[name='password']")
        password.send_keys("secret_sauce")
        login_button = driver.find_element(By.CSS_SELECTOR, "input[value='Login']")
        login_button.click()
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    finally:
        driver.quit()

def test_count_input_elements():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        assert len(inputs) == 3
    finally:
        driver.quit()        
