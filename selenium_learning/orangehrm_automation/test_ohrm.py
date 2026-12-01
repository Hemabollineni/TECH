import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

@pytest.fixture
def setup():
    options = Options()
    options.page_load_strategy = "none"

    start = time.perf_counter()
    driver = webdriver.Chrome(options=options)
    print(f"\nChrome startup: {time.perf_counter() - start:.2f}s")

    driver.maximize_window()

    start = time.perf_counter()
    driver.get("https://opensource-demo.orangehrmlive.com/")
    print(f"Page navigation: {time.perf_counter() - start:.2f}s")

    yield driver
    driver.quit()
    
@pytest.fixture
def login(setup):
    driver = setup
    wait = WebDriverWait(driver, 60)  
    
    username = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "username")
        )
    )
    username.send_keys("Admin")
    
    password = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "password")
        )
    )
    password.send_keys("admin123")
    
    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )
    login_button.click()
    
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        )
    )
    
    return driver

def test_openpage(setup):
    driver = setup
    wait = WebDriverWait(driver, 20)

    wait.until(EC.title_contains("OrangeHRM"))
    print("Page title:", driver.title)
    
# Dashboard assertions
def test_admin_login(login):
    driver = login
    wait = WebDriverWait(driver, 10)
    
    # Checks whether the browser navigated to a URL containing dashboard
    assert "dashboard" in driver.current_url.lower(), "Login failed or not redirected to dashboard"
   
    dashboard_heading = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        )
    )
    # Checks whether the actual Dashboard heading is visible on the page.
    assert dashboard_heading.is_displayed()
 
def test_navigate_pim(login):
    driver = login

    pim_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='pim']")

    for link in pim_links:
        print("PIM link text:", repr(link.text))
        print("PIM link href:", link.get_attribute("href"))