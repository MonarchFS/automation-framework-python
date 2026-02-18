#BasePage class that POMs will inherit
"""
Design goals:
- Provide safe, reusable wrappers around common actions.
- Keep POMs focused on locators + high-level flows.
- Use explicit waits from utils/waits.py to synchronize actions.
"""
import os
from typing import Optional

from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.expected_conditions import element_located_to_be_selected
from datetime import datetime
from utils import waits


class BasePage:
    """
        BasePage should be inherited by all page objects.

        Responsibilities:
        - Hold a reference to the WebDriver
        - Provide safe helpers: find, click, type, get_text, is_visible, open
        - Provide a screenshot helper (useful for debugging + later for failure capture)
        """

    def __init__(self,driver:WebDriver, default_timeout:int=waits.DEFAULT_TIMEOUT):
        self.driver = driver
        self.default_timeout = default_timeout

        # -------------------
        # Basic navigation
        # -------------------

        def open(self,url:str)->None:
            """
             Navigate to a URL.

             WHY: Centralizes navigation so we could add logging or additional checks here later.
              """
            self.driver.get(url)

        # -------------------
        # Find helpers (use explicit waits)
        # ------------------
        def find(self,by:By,locator:str,timeout:Optional[int]=None )->WebElement:
            """
             Wait for element to be visible and return it.

             WHY: Avoid using driver.find_element directly which may cause flaky tests.
             """
            return waits.wait_for_element(self.driver,by,locator,timeout or self.default_timeout)

        def find_clickable(self,by:By,locator:str,timeout:Optional[int]=None)->WebElement:
            return waits.wait_for_clickable(self.driver,by,locator,timeout or self.default_timeout)

        def find_all(self,by:By,locator:str,timeout:Optional[int]=None):
            return waits.wait_for_elements(self.driver,by,locator,timeout or self.default_timeout)

        # -------------------
        # Action helpers
        # -------------------

        def click(self,by:By,locator:str,timeout:Optional[int]=None)->None:
            """
             Wait for the element to be clickable then click.

             WHY:
             - Element might be in DOM but not interactable yet.
             - element.click() without waiting often leads to ElementClickInterceptedException.
            """
            element = self.find_clickable(by,locator,timeout)
            element.click()

        def type(self,by:By,locator:str,text:str,timeout:Optional[int]=None,clear_first: bool = True)->WebElement:
            """
             Type text into an input field.

              Best practice:
              - Clear first to avoid appended text
              - Wait for visibility before sending keys
              """
            element = self.find(by,locator,timeout)
            if clear_first:
                element.clear()
            element.send_keys(text)

        def get_text(self,by:By,locator:str,timeout:Optional[int]=None)->str:
            try:
                self.find(by,locator,timeout)
                return True
            except Exception:
                return False

        def take_screenshot(self,name:str='screenshot')->str:
            """
             Save a PNG screenshot to the logs folder (or current working dir if logs not present).
             Returns the path to the saved file.

             WHY: Useful during debugging and later when attaching artifacts in CI reports.
             """
            logs_dir= os.path.join(os.getcwd(), "logs")
            if not os.path.exists(logs_dir):
                os.makedirs(logs_dir,exist_ok=True)
            # filename include timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S%")
            file_path = os.path.join(logs_dir,f"{name}_{timestamp}.png")
            self.driver.save_screenshot(file_path)
            return file_path

