import pytest
from src.core.driver_factory import DriverFactory
from src.utils.config_loader import Config

@pytest.fixture(scope="function")
def page():
    print(">>> FIXTURE STARTED")
    factory = DriverFactory()
    page = factory.start()
    print(">>> PAGE CREATED:", page)
    yield page
    factory.stop()


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=None)

def pytest_configure(config):
    # parallel, allure etc. configured via pytest.ini
    pass
