from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchProduct:
    def __init__(self, driver):
        self.driver = driver
        self.search_txt = (By.ID, "small-searchterms")
        self.search_btn = (By.XPATH, "//button[text()='Search']")
        self.product_item = (By.XPATH, "//div[@class='search-results']//following::div[@class='item-box']")
        self.product_item = (By.XPATH, "//div[@class ='item-grid']//div[@class='item-box']")
        self.prod_item_no_res = (By.XPATH, "//div[@class='no-result']")
        #self.product_item = (By.XPATH, "//div[@class='search-results']//following::div[@class='item-box']//button[text()='Add to cart']")
        self.wait = WebDriverWait(self.driver, 10)

    def search_product_action(self, product_name):
        self.driver.find_element(*self.search_txt).send_keys(product_name)
        self.driver.find_element(*self.search_btn).click()
        try:
            self.wait.until(EC.presence_of_element_located(self.product_item))
        except TimeoutException:
            return []
        items = self.driver.find_elements(*self.product_item)
        print(f"Items found: {len(items)}")
        return  items




