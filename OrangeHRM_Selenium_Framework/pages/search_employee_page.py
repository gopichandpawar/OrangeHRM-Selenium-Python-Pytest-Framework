from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.search_employee_locators import SearchEmployeeLocator

class EmployeeSearchPage:
    def __init__(self,driver):
        self.driver = driver

    def SearchEmployee(self):
        pim = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, SearchEmployeeLocator.PIM))
        )
        pim.click()

        employment_status = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,SearchEmployeeLocator.EMPLOYMENT_STATUS))
        )
        employment_status.click()

        pick_up_emp_status = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,SearchEmployeeLocator.PICK_UP_EMP_STATUS))
        )
        pick_up_emp_status.click()

        search_emp = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, SearchEmployeeLocator.SEARCH_EMPLOYEE))
        )
        search_emp.click()