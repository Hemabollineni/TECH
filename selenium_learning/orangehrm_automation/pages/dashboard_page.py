
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        self.dashboard_heading = (
            By.XPATH, "//h6[normalize-space()='Dashboard']"
        )

        self.pim_menu = (
            By.CSS_SELECTOR, "a[href*='/pim/viewPimModule']"
        )

    def verify_dashboard(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.dashboard_heading
            )
        )

    
    def click_pim(self):
        self.wait.until(
            EC.element_to_be_clickable(self.pim_menu)
        ).click()

        self.wait.until(
            EC.url_contains("/pim/viewEmployeeList")
        )

