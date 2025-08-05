from multiprocessing.resource_tracker import register

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

class RegisterPage:
    def __init__(self, driver):
        self.driver = driver
        self.register_link = (By.XPATH, "//a[@class='ico-register']")
        self.gender_btn = (By.ID, "gender-female")
        self.first_name_txt = (By.ID, "FirstName")
        self.last_name_txt = (By.ID, "LastName")
        self.email_txt = (By.ID, "Email")
        self.password_txt = (By.ID, "Password")
        self.confirm_pass_txt = (By.ID, "ConfirmPassword")
        self.register_btn = (By.ID, "register-button")
        self.confirm_msg_txt = (By.CLASS_NAME, "result")
        self.log_out_btn = (By.XPATH, "//a[text()='Log out']")

    def create_new_registration(self):
        self.driver.find_element(*self.register_link).click()
        self.driver.find_element(*self.gender_btn).click()
        self.driver.find_element(*self.first_name_txt).send_keys("Vedanti")
        self.driver.find_element(*self.last_name_txt).send_keys("Bhanuse")
        self.driver.find_element(*self.email_txt).send_keys("vedantirb@gmail.com")
        self.driver.find_element(*self.password_txt).send_keys("Aarivrb@2014")
        self.driver.find_element(*self.confirm_pass_txt).send_keys("Aarivrb@2014")
        self.driver.find_element(*self.register_btn).click()

    def confirm_msg_box(self):
        return self.driver.find_element(*self.confirm_msg_txt).text

    def log_out(self):
        try:
            return self.driver.find_element(*self.log_out_btn)
        except NoSuchElementException:
            return None
