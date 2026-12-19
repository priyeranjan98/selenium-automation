from selenium.webdriver.common.by import By

class Loginpage:
    def __init__(self, driver):
        self.driver = driver
    def enter_username(self, username):
        self.driver.find_element(By. ID, "user-name").send_keys(username)
    def enter_password(self, password):
        self.driver.find_element(By. ID, "password").send_keys(password)
    def click_login(self):
        self.driver.find_element(By. ID, "login-button").click()
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()                