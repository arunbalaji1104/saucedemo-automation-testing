from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random


class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.products = (By.CLASS_NAME, "inventory_item")
        self.add_to_cart_buttons = (By.XPATH, "//button[text()='Add to cart']")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    def add_random_products(self, count=2):
        self.wait.until(EC.visibility_of_element_located(self.products))
        buttons = self.driver.find_elements(*self.add_to_cart_buttons)
        random_buttons = random.sample(buttons, count)

        for btn in random_buttons:
            btn.click()

    def get_cart_count(self):
        return self.driver.find_element(*self.cart_badge).text