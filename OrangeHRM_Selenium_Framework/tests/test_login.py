from pages.login_page import LoginPage
from utilities.config import URL, USERNAME, PASSWORD


def test_login_flow(driver):

    try:

        driver.get(URL)

        login = LoginPage(driver)
        login.login_flow(USERNAME,PASSWORD)
        print("Login Successful")

    except Exception as e:
        driver.save_screenshot("screenshots/login_failed.png")
        print("Script Failed :", e)
        raise