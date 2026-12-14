from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.edit_employee_locator import EditEmployeeLocator

class EmployeeEditPage:
    def __init__(self,driver):
        self.driver = driver

    def Click_Admin(self):
        admin = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, EditEmployeeLocator.ADMIN))
        )
        admin.click()

    def Click_Edit(self):
        edit = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH,EditEmployeeLocator.EDIT))
        )
        edit.click()

    def User_Roll(self):
        user_roll = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH,EditEmployeeLocator.USER_ROLL))
        )
        user_roll.click()

    def Select_User_Roll(self):
        select_user_roll = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH,EditEmployeeLocator.SELECT_USER_ROLL))
        )
        select_user_roll.click()

    def Click_Save(self):
        save = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH,EditEmployeeLocator.SAVE))
        )
        save.click()

    def Employee_Edit_Flow(self):
        self.Click_Admin()
        self.Click_Edit()
        self.User_Roll()
        self.Select_User_Roll()
        self.Click_Save()