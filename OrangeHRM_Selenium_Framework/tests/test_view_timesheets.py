from pages.view_timesheets_page import ViewTimesheetsPage
from pages.login_page import LoginPage
from utilities.config import URL,USERNAME,PASSWORD

def test_view_timesheet(driver):
    try:
        driver.get(URL)
        login = LoginPage(driver)
        login.login_flow(USERNAME,PASSWORD)

        view = ViewTimesheetsPage(driver)
        view.Click_Time()
        view.View_Timesheet()

    except Exception as e:
        driver.save_screenshot("screenshot/edit_failed.png")
        print("script failed :",e)
        raise