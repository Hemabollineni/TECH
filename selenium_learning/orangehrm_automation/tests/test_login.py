from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
import pytest

@pytest.mark.smoke
def test_valid_login(setup):
    driver = setup

    login_page = LoginPage(driver)

    # Perform login
    login_page.login("Admin", "admin123")

    # Verify Dashboard
    wait = WebDriverWait(driver, 20)

    dashboard = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        )
    )

    assert dashboard.text == "Dashboard"

@pytest.mark.regression
@pytest.mark.parametrize(
    "username,password",
    [
        ("invalid_user", "wrong_password"),
        ("Admin", "wrong_password"),
        ("invalid_user", "admin123")
    ],
    ids=[
        "both_invalid",
        "invalid_password",
        "invalid_username"
    ]
)
def test_invalid_login(setup, username, password):

    driver = setup

    login_page = LoginPage(driver)
    login_page.login(username, password)

    wait = WebDriverWait(driver, 15)

    error_message = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-alert-content-text")
        )
    )

    assert "Invalid credentials" in error_message.text