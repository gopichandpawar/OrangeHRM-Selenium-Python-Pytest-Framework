from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.add_employee_locators import AddEmployeeLocator

class AddEmployeePage:
    def __init__(self,driver):
        self.driver = driver

    def Click_Admin(self):
        admin = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH,AddEmployeeLocator.ADMIN))
        )
        admin.click()

    def Click_Add(self):
        add = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.ADD))
        )
        add.click()

    def Select_User_Roll(self):
        user_roll = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.SELECT_USER_ROLL))
        )
        user_roll.click()

    def Click__User_Roll(self):
        pick_up_user_roll = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.CLICK_USER_ROLL))
        )
        pick_up_user_roll.click()

    def Enter_Employee(self,emp_name1):
        emp_name = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, AddEmployeeLocator.EMP_NAME))
        )
        emp_name.send_keys(emp_name1['employee'])

    def Select_Status(self):
        status = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.SELECT_STATUS))
        )
        status.click()

    def Click_Status(self):
        click_status = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.CLICK_STATUS))
        )
        click_status.click()

    def Enter_Username(self,admin1):
        username = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, AddEmployeeLocator.USERNAME))
        )
        username.send_keys(admin1['admin'])

    def Enter__Password(self,password2):
        password = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, AddEmployeeLocator.PASSWORD))
        )
        password.send_keys(password2['password1'])

    def Enter_Confirm_Password(self,confirm_password2):
        confirm_password = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, AddEmployeeLocator.CONFIRM_PASS))
        )
        confirm_password.send_keys(confirm_password2['confirm_password1'])

    def Click_Save_Button(self):
        save = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, AddEmployeeLocator.SAVE))
        )
        save.click()

    def Add_Employee_Flow(self, data):
        self.Click_Admin()
        self.Click_Add()
        self.Select_User_Roll()
        self.Click__User_Roll()
        self.Enter_Employee(data)
        self.Select_Status()
        self.Click_Status()
        self.Enter_Username(data)
        self.Enter__Password(data)
        self.Enter_Confirm_Password(data)
        self.Click_Save_Button()