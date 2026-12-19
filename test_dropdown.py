from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# def test_product_dropdown():
#     driver = webdriver.Chrome()
#     try:
#         driver.get("https://www.saucedemo.com/")
#         username = driver.find_element(By.ID, "user-name")
#         username.send_keys("standard_user")
#         password = driver.find_element(By.ID, "password")
#         password.send_keys("secret_sauce")
#         login_button = driver.find_element(By.ID, "login-button")
#         login_button.click()
#         wait = WebDriverWait(driver, 10)
#         wait.until(EC.url_contains("inventory.html"))
#         sort_box = wait.until(EC.presence_of_element_located((By. CLASS_NAME, "product_sort_container")))
#         dropdown = Select(sort_box)
#         dropdown.select_by_visible_text("Price (low to high)")
#         assert sort_box.get_attribute("value") == "lohi"
#         dropdown.select_by_value("hilo")
#         assert sort_box.get_attribute("value") == "hilo"
#         dropdown.select_by_index(1)
#         assert sort_box.get_attribute("value") == "za"
#     finally:
#         driver.quit()
def test_product_dropdown():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")
        password = driver.find_element(By.ID, "password")
        password.send_keys("secret_sauce")
        login_button = driver.find_element(By.ID, "login-button")
        login_button.click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.url_contains("inventory.html"))

        locator = (By.CLASS_NAME, "product_sort_container")

        sort_box = wait.until(EC.presence_of_element_located(locator))
        dropdown = Select(sort_box)
        dropdown.select_by_visible_text("Price (low to high)")
        assert wait.until(EC.text_to_be_present_in_element_value(locator, "lohi"))

        sort_box = wait.until(EC.presence_of_element_located(locator))
        dropdown = Select(sort_box)
        dropdown.select_by_value("hilo")
        assert wait.until(EC.text_to_be_present_in_element_value(locator, "hilo"))

        sort_box = wait.until(EC.presence_of_element_located(locator))
        dropdown = Select(sort_box)
        dropdown.select_by_index(1)
        assert wait.until(EC.text_to_be_present_in_element_value(locator, "za"))

    finally:
        driver.quit()