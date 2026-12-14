from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.login_locators import LoginLocators


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, username):

        username_field = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(
                (By.XPATH, LoginLocators.USERNAME)
            )
        )

        username_field.send_keys(username)

    def enter_password(self, password):

        password_field = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(
                (By.XPATH, LoginLocators.PASSWORD)
            )
        )

        password_field.send_keys(password)

    def click_login(self):

        login_btn = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(
                (By.XPATH, LoginLocators.LOGIN)
            )
        )

        login_btn.click()

    def login_flow(self, username, password):

        self.enter_username(username)
        self.enter_password(password)
        self.click_login()