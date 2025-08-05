import pytest
from selenium.common import TimeoutException

from dataModel import login_page
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dataModel import register_page
from test_cases.conftest import setup_browser



class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, setup_browser):
        self.driver = setup_browser
        self.login_pg = login_page.LoginPage(self.driver)
        self.wait = WebDriverWait(self.driver, 10)

    @pytest.mark.smoke
    def test_valid_login(self, register_before_login):
        self.login_pg.login_action("vedantirb@gmail.com", "Aarivrb@2014")
        try:
            element = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Log out']")))
        except TimeoutException:
            assert False, "Could not proceed login"
        assert element


    @pytest.mark.invalid
    @pytest.mark.parametrize("username, password",[("invalidlogin@gmail.com","qwert@12345"),("justtest@gmail.com","passowrd@1234")])
    def test_invalid_login(self, username, password):
        self.login_pg.login_action(username, password)
        assert "unsuccessful" in self.login_pg.login_message()
