from selenium import webdriver
from selenium.webdriver.common.by import By

def test_checkbox():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/checkboxes")
        checkbox = driver.find_element(By. CSS_SELECTOR, "input[type='checkbox']")
        assert checkbox.is_selected() == False
        checkbox.click()
        assert checkbox.is_selected() == True
        checkbox.click()
        assert checkbox.is_selected() == False
    finally:
        driver.quit()