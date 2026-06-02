import pytest
from selenium.webdriver.remote.webdriver import WebDriver


class BaseTest:
    driver = None

    # автоматически прокидывает driver в self.driver, pytest сам вызовет эту фикстуру
    # нужно, чтобы не передавать driver в каждый тест
    @pytest.fixture(scope='function', autouse=True)
    def setup(self, driver):
        self.driver: WebDriver = driver
