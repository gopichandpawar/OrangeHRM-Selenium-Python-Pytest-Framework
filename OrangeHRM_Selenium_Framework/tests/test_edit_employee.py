from pages.login_page import LoginPage
from pages.edit_employee_page import EmployeeEditPage
from utilities.config import URL,USERNAME,PASSWORD

def test_edit_employee(driver):
    try:
        driver.get(URL)
        login = LoginPage(driver)
        login.login_flow(USERNAME,PASSWORD)

        search = EmployeeEditPage(driver)
        search.Employee_Edit_Flow()

    except Exception as e:
        driver.save_screenshot("screenshot/search_failed.png")
        print("script failed :",e)
        raise