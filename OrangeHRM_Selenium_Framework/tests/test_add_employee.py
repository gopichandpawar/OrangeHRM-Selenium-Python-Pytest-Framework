from pages.login_page import LoginPage
from pages.add_employee_page import AddEmployeePage
from utilities.config import URL, USERNAME, PASSWORD
from test_data.test_data1 import EMPLOYEE

def test_add_employee_flow(driver):
    try:
        driver.get(URL)

        login = LoginPage(driver)
        login.login_flow(USERNAME, PASSWORD)

        admin = AddEmployeePage(driver)
        admin.Add_Employee_Flow(EMPLOYEE)

    except Exception as e:
        driver.save_screenshot("screenshots/admin_failed.png")
        print("Script Failed :", e)
        raise