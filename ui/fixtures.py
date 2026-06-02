import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from ui.pages.base_page import BasePage
from ui.pages.main_page import MainPage
from ui.pages.car_parts_page import CarPartsPage


# создание объектов страниц для тестов
@pytest.fixture
def base_page(driver):
    return BasePage(driver=driver)


@pytest.fixture
def main_page(driver):
    return MainPage(driver=driver)


@pytest.fixture
def car_parts_page(driver):
    return CarPartsPage(driver=driver)


# создание драйвера
def get_driver():
    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service)

    browser.maximize_window()
    browser.get("https://www.farpost.ru/")

    return browser


# получаем браузер, отдаем в тесты и при завершении - выходим
@pytest.fixture(scope='function')
def driver():
    browser = get_driver()

    yield browser

    browser.quit()
