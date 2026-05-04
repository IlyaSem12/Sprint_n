#./pages/main_page.py
import allure
from locators.main_page_locators import *
from locators.common_locators import *
from pages.base_page import BasePage
from pages.components.yamaps_form import YaMapsForm
from pages.components.destination_inputs import DestinationInputs
from pages.components.transport_picker import TransportPicker
from pages.components.tariff_picker import TariffPicker
from pages.components.taxi_order_status import TaxiOrderStatus
from config import *


class MainPage(BasePage):

    def __init__(self, browser):
        super().__init__(browser)
        # Передаем browser в компоненты
        self.yamaps_form = YaMapsForm(browser)
        self.dst_inputs = DestinationInputs(browser)
        self.transport_picker = TransportPicker(browser)
        self.tariff_picker = TariffPicker(browser)
        self.taxi_order_status = TaxiOrderStatus(browser)
    
    @allure.step('Ожидаем загрузку страницы по появлению поля Яндекс')
    def wait_for_load_main_page(self):
        self.wait_visible(HEADER_YANDEX_LOGO, 5)
