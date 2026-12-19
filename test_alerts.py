from selenium import webdriver
from selenium.webdriver.common.by import By

def test_simple_alert():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")
        alert_button = driver.find_element(By. CSS_SELECTOR, "button[onclick='jsAlert()']")
        alert_button.click()
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS Alert"
        alert.accept()
        result = driver.find_element(By. ID, "result")
        assert result.text == "You successfully clicked an alert"
    finally:
        driver.quit()

def test_confim_alert():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")
        alert_button = driver.find_element(By. CSS_SELECTOR, "button[onclick='jsConfirm()']")
        alert_button.click()
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS Confirm"
        alert.dismiss()
        result = driver.find_element(By.ID, "result")
        assert result.text == "You clicked: Cancel" 
    finally:
        driver.quit() 

def test_promt_alert():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")
        alert_button = driver.find_element(By. CSS_SELECTOR, "button[onclick='jsPrompt()']")
        alert_button.click()
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS prompt" 
        alert.send_keys("Priye Ranjan")
        alert.accept()
        result = driver.find_element(By. ID, "result")
        assert result.text == "You entered: Priye Ranjan"
    finally:
        driver.quit()           