from selenium import webdriver
from selenium.webdriver.common.by import By

def test_iframe():
    driver = webdriver.Chrome()
    try:
        driver.get("https://the-internet.herokuapp.com/iframe")
        frame = driver.find_element(By. ID, "mce_0_ifr")
        driver.switch_to.frame(frame)
        editor = driver.find_element(By. ID, "tinymce")
        assert editor.text == "Your content goes here."
        driver.switch_to.default_content()
        heading = driver.find_element(By. TAG_NAME, "h3")
        assert heading.text == "An iFrame containing the TinyMCE WYSIWYG Editor"
    finally:
        driver.quit()