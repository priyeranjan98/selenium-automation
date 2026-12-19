from selenium import webdriver
from selenium.webdriver.common.by import By

def test_multiple_windows():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/windows")
        original_window = driver.current_window_handle
        link = driver.find_element(By. LINK_TEXT, "Click Here")
        link.click()
        all_windows = driver.window_handles
        assert len(all_windows) == 2
        for window in all_windows:
            if window != original_window:
              driver.switch_to.window(window)
        heading = driver.find_element(By. TAG_NAME, "h3")
        assert heading.text == "New Window"
        driver.switch_to.window(original_window)
        heading = driver.find_element(By.TAG_NAME, "h3")
        assert heading.text == "Opening a new window"
    finally:
        driver.quit() 
