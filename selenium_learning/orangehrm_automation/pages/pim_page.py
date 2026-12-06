
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PIMPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        self.add_employee_link = (
            By.XPATH, "//a[normalize-space()='Add Employee']"
        )

        self.first_name = (By.NAME, "firstName")
        self.middle_name = (By.NAME, "middleName")
        self.last_name = (By.NAME, "lastName")

        self.save_button = (
            By.XPATH, "//button[normalize-space()='Save']"
        )

        self.personal_details_heading = (
            By.XPATH, "//h6[normalize-space()='Personal Details']"
        )

        self.employee_name_label = (
            By.XPATH, "//label[normalize-space()='Employee Name']"
        )

        self.search_button = (
            By.XPATH, "//button[normalize-space()='Search']"
        )

    def click_add_employee(self):
        self.wait.until(
            EC.element_to_be_clickable(self.add_employee_link)
        ).click()

    def add_employee(self, first_name, last_name):
        self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        ).send_keys(first_name)

        self.driver.find_element(
            *self.last_name
        ).send_keys(last_name)

        # Wait for loading overlay to disappear
        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CLASS_NAME, "oxd-form-loader")
            )
        )

        self.wait.until(
            EC.element_to_be_clickable(self.save_button)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.personal_details_heading
            )
        )

    def search_employee(self, first_name, last_name):

        employee_label = self.wait.until(
            EC.presence_of_element_located(
                self.employee_name_label
            )
        )

        employee_group = employee_label.find_element(
            By.XPATH,
            "./ancestor::div[contains(@class,'oxd-input-group')]"
        )

        employee_input = employee_group.find_element(
            By.TAG_NAME, "input"
        )

        employee_input.send_keys(first_name)

        suggestion = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[@role='option']")
            )
        )

        suggestion.click()

        self.wait.until(
            EC.element_to_be_clickable(self.search_button)
        ).click()

        result_row = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    f"//div[contains(@class,'oxd-table-row') "
                    f"and contains(.,'{first_name}') "
                    f"and contains(.,'{last_name}')]"
                )
            )
        )

        return result_row.text
