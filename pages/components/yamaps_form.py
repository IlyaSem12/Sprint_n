#./pages/componets/yamaps_form.py
import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from config import *


class YaMapsForm(BasePage):
    
    @allure.step('Проверяем наличие точки "А"')
    def is_visible_point_a(self) -> bool:
        return self.is_visible(MainPageLocators.YaMapsLocators.POINT_A)
    
    @allure.step('Проверяем наличие точки "B"')
    def is_visible_point_b(self) -> bool:
        return self.is_visible(MainPageLocators.YaMapsLocators.POINT_B)