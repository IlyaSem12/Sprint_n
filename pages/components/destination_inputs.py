#./pages/componets/destination_inputs.py
import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from config import *


class DestinationInputs(BasePage):

    @allure.step('Заполняем поле "Откуда"')
    def fill_from_input(self, text:str):
        self.send_text(MainPageLocators.DstInputs.FROM_INPUT, text)
    
    @allure.step('Заполняем поле "Куда"')
    def fill_input_to(self, text:str):
        self.send_text(MainPageLocators.DstInputs.TO_INPUT, text)