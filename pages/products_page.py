from selenium.webdriver.common.by import By
class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
    def add_to_cart(self):
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    def remove_from_cart(self):
        self.driver.find_element(By. ID, "remove-sauce-labs-backpack").click()
    def get_cart_count(self):
        cart_badge = self.driver.find_elements(By. CLASS_NAME, "shopping_cart_badge")
        if len(cart_badge) == 0:
            return 0
        return int(cart_badge[0].text)
