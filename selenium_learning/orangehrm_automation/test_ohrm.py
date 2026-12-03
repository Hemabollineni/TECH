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
    wait = WebDriverWait(driver, 15)

    # 1. Open PIM
    driver.find_element(
        By.CSS_SELECTOR,
        "a[href*='/pim/viewPimModule']"
    ).click()

    wait.until(EC.url_contains("/pim/viewEmployeeList"))

    # 2. Click Add Employee
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Add Employee']")
        )
    ).click()

    wait.until(EC.url_contains("/pim/addEmployee"))

    # 3. Enter employee details
    first_name = "Auto"
    middle_name = "Test"
    last_name = "Employee"

    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "firstName")
        )
    ).send_keys(first_name)

    driver.find_element(By.NAME, "middleName").send_keys(middle_name)
    driver.find_element(By.NAME, "lastName").send_keys(last_name)

    # 4. Save employee
    wait.until(
        EC.invisibility_of_element_located(
            (By.CLASS_NAME, "oxd-form-loader")
        )
    )

    save_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Save']")
        )
    )

    save_button.click()
    # 5. Verify Personal Details page
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[normalize-space()='Personal Details']")
        )
    )

    print("Employee saved successfully")

    # 6. Navigate to Employee List
    driver.find_element(
        By.CSS_SELECTOR,
        "a[href*='/pim/viewPimModule']"
    ).click()

    wait.until(EC.url_contains("/pim/viewEmployeeList"))

    # 7. Search employee by name
    employee_name_label = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//label[normalize-space()='Employee Name']")
        )
    )

    employee_group = employee_name_label.find_element(
        By.XPATH,
        "./ancestor::div[contains(@class, 'oxd-input-group')]"
    )

    employee_name_input = employee_group.find_element(
        By.TAG_NAME, "input"
    )

    employee_name_input.send_keys(first_name)

    # Wait for autocomplete suggestions
    suggestion = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//div[@role='option']")
        )
    )

    suggestion.click()

    # 8. Click Search
    driver.find_element(
        By.XPATH,
        "//button[normalize-space()='Search']"
    ).click()

    # 9. Verify employee in Employee List
    result_row = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//div[contains(@class,'oxd-table-row') "
                f"and contains(.,'{first_name}') "
                f"and contains(.,'{last_name}')]"
            )
        )
    )

    row_text = result_row.text

    assert first_name in row_text
    assert last_name in row_text

    print("Employee verified in Employee List:", row_text)