from selenium import webdriver

def test_open_browser():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.python.org/")
        assert driver.title == "Welcome to Python.org"
    finally:
        driver.quit()