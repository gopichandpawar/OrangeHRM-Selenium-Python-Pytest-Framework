from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.logout_locators import LogoutLocator

class LogoutPage:
    def __init__(self,driver):
        self.driver = driver

    def Click_Manda_User(self):
        manda_user = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,LogoutLocator.MANDA_USER))
        )
        manda_user.click()

    def Click_Logout(self):
         logout = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, LogoutLocator.MANDA_USER))
        )
         logout.click()