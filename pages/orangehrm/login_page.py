from selenium.webdriver.common.by import By
from core.base.base_page import BasePage


class LoginPage(BasePage):
    """
     Page Object for OrangeHRM Login Page.

    WHAT:
    Encapsulates all locators and actions related to login.

    WHY:
    - Keeps tests clean
    - Centralizes locator changes
    - Supports reusable business actions

    DESIGN:
    - Inherits from BasePage
    - Uses explicit waits via BasePage methods
    """

    # -------- Locators --------
    USERNAME_INPUT = (By.NAME, 'username') #tuple
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text() = 'Dashboard']" )

    # -------- Page Actions --------
    def enter_username(self,username:str):
        self.type(*self.USERNAME_INPUT, text= username)
        # * is argument unpacking in Python for tuple since our tuple has 2 values

    def enter_password(self,password:str):
        self.type(*self.PASSWORD_INPUT, text = password)

    def click_login(self):
        self.click(*self.LOGIN_BUTTON)

    def login(self,username:str,password:str):
        """
         Business action: Perform full login.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_dashboard_displayed(self,)->bool:
        """
         Verify successful login.
        """
        return self.is_visible(*self.DASHBOARD_HEADER)

