from selenium import webdriver
from selenium.webdriver.common.by import By

def test_remove_from_cart():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    try:
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By. ID, "user-name").send_keys("standard_user")
        driver.find_element(By. ID, "password").send_keys("secret_sauce")
        driver.find_element(By. ID, "login-button").click()
        add_cart = driver.find_element(By. ID, "add-to-cart-sauce-labs-backpack")
        add_cart.click()
        add_item = driver.find_element(By. CLASS_NAME, "shopping_cart_badge")
        assert add_item.text == "1"
        remove_cart = driver.find_element(By. ID, "remove-sauce-labs-backpack")
        remove_cart.click()
        cart_item = driver.find_elements(By. CLASS_NAME, "shopping_cart_badge")
        assert len(cart_item) == 0
    finally:
        driver.quit()