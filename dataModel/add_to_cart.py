import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from dataModel import search_product


class AddToCart:
    def __init__(self, driver):
        self.driver = driver
        self.add_btn = (By.XPATH, ".//button[text()='Add to cart']")
        self.confirm_msg_txt = (By.XPATH, "//div[contains(@class,'bar-notification success')]//p[@class='content']")
        self.shop_cart_btn = (By.CLASS_NAME, "ico-cart")
        self.cart_table_items = (By.XPATH, "//table[@class='cart']//tbody//tr")
        self.cart_cost_item = (By.XPATH, ".//span[@class='product-subtotal']")
        self.bill_amount_txt = (By.XPATH, "//table[@class='cart-total']//tbody//tr[@class='order-total']//span[@class='value-summary']")
        self.wait = WebDriverWait(self.driver, 10)


    def add_to_cart_action(self, product_items):
        msg = None
        for item in product_items:
            print(item.find_element(By.XPATH, ".//h2[@class='product-title']//a").text)
            item.find_element(By.XPATH, ".//button[text()='Add to cart']").click()
            msg = self.confirmation_message()
            self.wait.until(EC.invisibility_of_element(self.confirm_msg_txt))
        return product_items, msg

    def confirmation_message(self):
        return self.driver.find_element(*self.confirm_msg_txt).text

    def confirmation_message_locator(self):
        return self.driver.find_element(*self.confirm_msg_txt)

    def shopping_cart_action(self):
        self.driver.find_element(*self.shop_cart_btn).click()

    def get_cart_list_items(self):
        return self.driver.find_elements(*self.cart_table_items)

    def get_sub_total(self, items):
        total = 0
        for each in items:
            cost = each.find_element(*self.cart_cost_item).text
            cost_value = float(cost.replace('$', '').replace(',', ''))
            total+=cost_value
        formatted = f"${total:,.2f}"
        print(f"Cost:{formatted}")
        return formatted

    def get_bill_total(self):
        return self.driver.find_element(*self.bill_amount_txt).text



