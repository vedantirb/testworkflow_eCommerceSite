from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutCart:
    def __init__(self, driver):
        self.driver = driver
        self.term_of_service = (By.ID, "termsofservice")
        self.checkout_btn = (By.ID, "checkout")
        self.state_option = (By.ID, "BillingNewAddress_StateProvinceId")
        self.continue_btn = (By.XPATH, "//button[text()='Continue']")
        self.final_continue = (By.XPATH, "//div[@id='billing-buttons-container']//button[text()='Continue']")
        self.shipping_continue = (By.XPATH, "//div[@id='shipping-method-buttons-container']//button[text()='Continue']")
        self.payment_continue = (By.XPATH, "//div[@id='payment-method-buttons-container']//button[text()='Continue']")
        self.confirm_continue = (By.XPATH, "//div[@id='payment-info-buttons-container']//button[text()='Continue']")
        self.confirm_btn = (By.XPATH, "//div[@id='confirm-order-buttons-container']//button[text()='Confirm']")
        self.wait = WebDriverWait(self.driver, 10)

    def checkout_action(self):
        self.driver.find_element(*self.term_of_service).click()
        self.driver.find_element(*self.checkout_btn).click()

    def fill_up_address(self):
        select_country = self.driver.find_element(By.ID, "BillingNewAddress_CountryId")
        select_state = self.driver.find_element(*self.state_option)
        country_options = Select(select_country)
        country_options.select_by_visible_text("India")
        self.wait.until(EC.element_to_be_clickable(self.state_option))
        state_option = Select(select_state)
        state_option.select_by_visible_text("Karnataka")
        self.driver.find_element(By.ID, "BillingNewAddress_City").send_keys("Bangalore")
        self.driver.find_element(By.ID, "BillingNewAddress_Address1").send_keys("Nikoo homes1, Thanisandra")
        self.driver.find_element(By.ID, "BillingNewAddress_ZipPostalCode").send_keys("500046")
        self.driver.find_element(By.ID, "BillingNewAddress_PhoneNumber").send_keys("9920212634")

    def continue_action(self):
        self.wait.until(EC.presence_of_element_located(self.continue_btn))
        self.driver.find_element(*self.continue_btn).click()

    def continue_final(self):
        continue_final = self.driver.find_element(*self.final_continue)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", continue_final)
        print("Button displayed:", continue_final.is_displayed())
        print("Button enabled:", continue_final.is_enabled())
        #bill_continue_btn = self.wait.until(EC.element_to_be_clickable(self.final_continue))
        #self.driver.execute_script("arguments[0].click();", bill_continue_btn)
        continue_final.click()
        self.driver.find_element(*self.shipping_continue).click()
        self.driver.find_element(*self.payment_continue).click()
        confirm_btn = self.wait.until(EC.element_to_be_clickable(self.confirm_continue))
        confirm_btn.click()
        self.driver.find_element(*self.confirm_btn).click()

    def confirmation_message(self):
        return self.driver.find_element(By.XPATH, "//div[@class='title']").text




