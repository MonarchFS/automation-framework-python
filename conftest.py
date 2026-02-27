import pytest
import logging
import os
import datetime

from core.driver.driver_factory import DriverFactory
from utils.config_loader import Config


@pytest.fixture(scope="session", autouse=True) #autouse will run it automatically
def setup_logging():
    """
    Simple logging setup for entire test session
    """

    os.makedirs("logs", exist_ok=True)

    log_file = "logs/test.log"

    # Create file handler manually
    file_handler = logging.FileHandler(log_file)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    file_handler.setFormatter(formatter)

    # Get root logger and attach handler
    #Root logger = main logging system, Any logging call anywhere in the project goes to the file.
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(file_handler)

    print("Logging initialized. Writing to logs/test.log")

    logging.info("==== Test Session Started ====")

    yield

    logging.info("==== Test Session Ended ====")



def pytest_addoption(parser):  #pytest hook function.
    """
    Adds custom command line options to pytest.
    Example usage:
        pytest --env=qa

        And it automatically loads:config/qa.yaml
    """

    parser.addoption("--env",
                     action="store",
                     default="dev",
                     help="Environment to run tests against: dev / qa / prod"
                     )

@pytest.fixture(scope = "session")
def config(request): #request is a special pytest object that gives access to Test context,CLI options,Configuration,Current test info
    """
    Session-scoped configuration fixture.

    WHAT:
    Loads environment configuration once per test session.

    WHY:
    - Avoid reloading config for every test
    - Provides centralized access to environment settings

    HOW:
    pytest --env=qa
        → request.config.getoption("--env")
        → loads config/qa.yaml
    """

    env = request.config.getoption("--env")
    print(f"\nCreating Config for env: {env}")
    return Config(env=env)


@pytest.fixture
def driver(config):
    """
    Function-scoped driver fixture.

    WHAT:
    Creates a fresh browser for each test.

    WHY:
    - Ensures test isolation
    - Required for parallel execution later
    - Prevents state leakage between tests
    """

    driver = DriverFactory.create_driver(config)

    #open base url automatically
    driver.get(config.ui_base_url)

    yield driver

    #teardown
    DriverFactory.quit_driver(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call): #hooks are functions we  write that run during  pytest trigger events
    """
    pytest_runtest_makereportpytest_runtest_makereport means Run this function when pytest creates the test result.
    This hook runs after each test phase.
    We check if the test failed and capture screenshot if driver exists.
    """
    # Execute all other hooks to get the report object
    outcome = yield
    report = outcome.get_result()

    #only check actual test execution
    if report.when == "call" and report.failed:
        #check if driver fixture is used(UI Test)
        driver = item.funcargs.get("driver",None)

        if driver:
            os.makedirs(" screenshots",exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name
            file_path = f" screenshots/{test_name}_{timestamp}.png"

            driver.save_screenshot(file_path)
            print(f"Screenshot saved to {file_path}")