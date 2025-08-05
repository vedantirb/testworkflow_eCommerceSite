import os
import time
import random

import pytest

import undetected_chromedriver as uc
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from dataModel import register_page

@pytest.fixture
def setup_browser(request):
    #chrome option to ignore auto captcha
    options = uc.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")
    # Optional: Set a realistic user-agent
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                         "AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/115.0.0.0 Safari/537.36")
    #regular chrome option
    option = Options()
    option.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_settings.popups": False
    })

    option.add_argument("--disable-popup-blocking")
    option.add_argument("--disable-notifications")
    option.add_argument("--disable-infobars")
    option.add_argument("--disable-blink-features=AutomationControlled")
    option.add_argument("--disable-features=PasswordLeakDetection")
    option.add_argument("--incognito")
    # option.add_argument("--headless")


    #driver = webdriver.Chrome(options=option)
    driver = uc.Chrome(options=options)
    driver.maximize_window()
    driver.get("https://demo.nopcommerce.com/")
    time.sleep(random.uniform(3, 6))
    actions = ActionChains(driver)
    actions.move_by_offset(100, 100).perform()
    time.sleep(random.uniform(2, 4))
    driver.execute_script("window.scrollBy(0, 300);")
    time.sleep(random.uniform(2, 3))
    driver.implicitly_wait(5)
    yield driver
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        screenshots_dir = "screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)
        timestamp = int(time.time())
        file_name = f"{screenshots_dir}/{request.node.name}_{timestamp}.png"
        driver.save_screenshot(file_name)
    driver.quit()


@pytest.fixture
def register_before_login(setup_browser):
    driver = setup_browser
    reg_pg = register_page.RegisterPage(driver)
    reg_pg.create_new_registration()
    logout_btn = reg_pg.log_out()
    if logout_btn:logout_btn.click()
    return driver

# Hook to access test result
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

