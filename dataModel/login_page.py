from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.login_link = (By.CLASS_NAME, "ico-login")
        self.email_txt = (By.ID, "Email")
        self.password_txt = (By.ID, "Password")
        self.login_btn = (By.XPATH, "//button[text()='Log in']")
        self.login_msg = (By.XPATH, "//div[contains(@class,'message-error')]")

    def login_action(self, username, password):
        self.driver.find_element(*self.login_link).click()
        self.driver.find_element(*self.email_txt).send_keys(username)
        self.driver.find_element(*self.password_txt).send_keys(password)
        self.driver.find_element(*self.login_btn).click()

    def login_message(self):
        return self.driver.find_element(*self.login_msg).text

