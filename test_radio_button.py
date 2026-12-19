from selenium import webdriver
from selenium.webdriver.common.by import By

def test_radio_button():
    driver = webdriver.Chrome()
    try:
        driver.get("https://demoqa.com/radio-button")
        yes_radio = driver.find_element(By. ID, "yesRadio")
        impressive_radio = driver.find_element(By.ID, "impressiveRadio")
        yes_radio.click()
        assert yes_radio.is_selected() == True
        impressive_radio.click()
        assert impressive_radio.is_selected() == True
        assert yes_radio.is_selected() == False
    finally:
        driver.quit()