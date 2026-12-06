
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage


@pytest.fixture
def setup():

    options = Options()
    options.page_load_strategy = "normal"

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    try:
        driver.get("https://opensource-demo.orangehrmlive.com/")

        yield driver

    finally:
        driver.quit()


@pytest.fixture
def login(setup):

    driver = setup

    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")

    return driver
