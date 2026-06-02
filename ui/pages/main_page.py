from ui.pages.base_page import BasePage
from ui.locators.main_page_locators import MainPageLocators
from ui.pages.car_parts_page import CarPartsPage


class MainPage(BasePage):
    locators = MainPageLocators()

    # перейти на страницу "Автозапчасти"
    def go_to_car_parts(self):
        self.click(MainPageLocators.CAR_PARTS_LOCATOR)
        return CarPartsPage(self.driver)
