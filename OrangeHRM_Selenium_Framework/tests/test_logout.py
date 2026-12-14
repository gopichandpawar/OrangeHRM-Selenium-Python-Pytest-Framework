from pages.login_page import LoginPage
from pages.logout_page import LogoutPage
from utilities.config import URL,USERNAME,PASSWORD

def test_logout(driver):
    try:
        driver.get(URL)
        login = LoginPage(driver)
        login.login_flow(USERNAME,PASSWORD)

        logout = LogoutPage(driver)
        logout.Click_Manda_User()
        logout.Click_Logout()

    except Exception as e:
        driver.save_screenshot("screenshot/logout_failed.png")
        print("script failed :",e)
        raise