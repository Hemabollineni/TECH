
from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage


def test_navigate_pim(login):

    driver = login
    
    
def test_add_employee(login):
    driver = login
    
    # Open PIM
    dashboard_page = DashboardPage(driver)
    dashboard_page.verify_dashboard()
    dashboard_page.click_pim()

    # Generate unique employee name
    unique_id = datetime.now().strftime("%H%M%S%f")

    first_name = "Auto" + unique_id
    last_name = "Employee"

    # Add employee
    pim_page = PIMPage(driver)
    pim_page.click_add_employee()

    pim_page.add_employee(first_name, last_name)

    # Navigate back to Employee List
    dashboard_page.click_pim()

    # Search and verify employee
    result = pim_page.search_employee(first_name, last_name)

    assert first_name in result
    assert last_name in result

    print("Employee successfully verified:", result)
