#Read browser name from config
# Apply headless if needed
# Return driver
#will use Selenium Manager (no driver downloads required).
from requests import options
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

class DriverFactory:
    """
    centralized driver creation

    what:
    creates driver based on configuration

    why:
    - Supports multi-browser execution
    - Avoids hardcoding browser in tests
    - Makes framework scalable and maintainable

    DESIGN DECISIONS:
    - Uses Selenium Manager (no driver path required)
    - No implicit waits (we will use explicit waits later)
    - Window size controlled here
    """

    @staticmethod # can call this method without creating an object.
    #liike DriverFactory.create_driver(config)
    def create_driver(config):
        browser = config.browser.lower()
        headless = config.headless
        print("Browser from config:", config.browser)

        if browser == "chrome":
            options = ChromeOptions()

            if headless:
                options.add_argument("--headless=new") #donot give any space in headless wud result in crash

            options.add_argument("--start-maximized")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")

            driver = webdriver.Chrome(options=options)

        elif browser == "firefox":
            options = FirefoxOptions()
            options.headless = headless

            driver = webdriver.Firefox(options=options)

        elif browser == "edge":
            options = EdgeOptions()

            if headless:
                options.add_argument("--headless=new")

            driver = webdriver.Edge(options=options)

        else:
            raise ValueError(f"Unknown browser: {browser}")

        # IMPORTANT: Do not use implicit wait (bad practice) below is to avoid any implicit wait time
        driver.implicitly_wait(0)

        return driver

    @staticmethod
    def quit_driver(driver):
        """
        safe driver cleanup
        """
        if driver:
            driver.quit()




