#explicit wait helpers , Explicit waits make tests stable and deterministic
from selenium.webdriver.common import by
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

DEFAULT_TIMEOUT = 10 #Explicit waits make tests stable and deterministic


def wait_for_element(driver:WebDriver,by:By,locator:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
        Wait until the element located by (by, locator) is present in the DOM and visible.

        WHY:
        - Present + visible is the most common expectation before interacting with an element.
        - Using visibility avoids ElementNotInteractable errors when element is off-screen or hidden.

        RETURNS:
        - WebElement when visible.

        RAISES:
        - selenium.common.exceptions.TimeoutException if not found within timeout.
        """
    wait = WebDriverWait(driver,timeout)
    return wait.until(EC.visibility_of_element_located((by, locator))) #EC is expected_conditions check imports
    #visibility_of_element_located(locator)  we are sending the iid and locator so we use tuple(by,locator)


def wait_for_clickable(driver:WebDriver,by:By,locator:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
       Wait until the element is visible and clickable (enabled + visible).

       Useful before click actions.
    """
    wait = WebDriverWait(driver,timeout)
    return wait.until(EC.element_to_be_clickable((by,locator)))


def wait_for_presence(driver:WebDriver,bY:By,locator:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
        Wait until the element is present in the DOM (may or may not be visible).
        Useful when you need access to element attributes or when visibility is not required.
    """
    wait = WebDriverWait(driver,timeout)
    return wait.until(EC.presence_of_element_located((by,locator)))


def wait_for_elements(driver:WebDriver,by:By,locator:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
        Wait until at least one element is present and return the list of elements.
    """
    wait = WebDriverWait(driver,timeout)
    return wait.until(EC.presence_of_all_elements_located((by,locator)))

def wait_for_title_contains(driver:WebDriver,by:By,text:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
        Wait until the document title contains `text`.
        Returns True if condition satisfied; otherwise raises TimeoutException.
    """
    wait = WebDriverWait(driver,timeout)
    return wait.until(EC.title_contains(text))


def wait_for_url_contains(driver:WebDriver,by:By,partial_url:str,timeout:int = DEFAULT_TIMEOUT)-> WebElement:
    """
       Wait until the current URL contains `partial_url`.
       Useful for page transitions after actions.
    """
    wait = WebDriverWait(driver,timeout)
    return wait.untiil(EC.url_contains(partial_url))
