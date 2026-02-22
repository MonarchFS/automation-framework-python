import pytest

from core.driver.driver_factory import DriverFactory
from utils.config_loader import Config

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