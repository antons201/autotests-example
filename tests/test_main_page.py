import pytest
from base_test import BaseTest


class TestMainPage(BaseTest):
    @pytest.mark.UI
    def test_open_car_parts_page(self, main_page, car_parts_page):
        main_page.go_to_car_parts()
        assert car_parts_page.get_url() == "https://www.farpost.ru/zapchasti/"
