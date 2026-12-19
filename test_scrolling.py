from selenium import webdriver

def test_scrolling():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/large")
        driver.execute_script("window.scrollBy(0, 500)")
        position = driver.execute_script("return window.scrollY")
        assert position > 0 
        driver.execute_script("window.scrollBy(0, -500)")
        position = driver.execute_script("return window.scrollY")
        assert position == 0 
    finally:
        driver.quit()