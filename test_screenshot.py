from selenium import webdriver

def test_screenshot():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com/")
        result = driver.save_screenshot("login_page.png")
        assert result == True
    finally:
        driver.quit()