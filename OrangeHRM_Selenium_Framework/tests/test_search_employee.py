from pages.login_page import LoginPage
from pages.search_employee_page import EmployeeSearchPage
from utilities.config import URL,USERNAME,PASSWORD

def test_search_employee(driver):
    try:
        driver.get(URL)
        login = LoginPage(driver)
        login.login_flow(USERNAME,PASSWORD)

        search = EmployeeSearchPage(driver)
        search.SearchEmployee()

    except Exception as e:
        driver.save_screenshot("screenshot/search_failed.png")
        print("script failed :",e)
        raise