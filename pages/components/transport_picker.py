#./pages/componets/yamaps_form.py
import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from config import *


class TransportPicker(BasePage):

    @allure.step('Проверяем наличие элемента выбора транспорта')
    def is_visible_transport_picker(self) -> bool:
        return self.is_visible(MainPageLocators.TransportPickerLocators.TYPE_PICKER)
    
    @allure.step('Проверяем что элемент выбора транспорта загрузился')
    def wait_load_transport_picker(self) -> bool:
        return self.wait_visible(MainPageLocators.TransportPickerLocators.TYPE_PICKER)

    @allure.step("Получаем текст стоимости маршрута")
    def get_result_text(self) -> str:
        return self.get_text(MainPageLocators.TransportPickerLocators.RESULT_TEXT)

    @allure.step("Получаем длительность маршрута")
    def get_duration_text(self) -> str:
        return self.get_text(MainPageLocators.TransportPickerLocators.RESULT_DURATION)
    
    @allure.step("Нажимаем кнопку вызова такси")
    def click_call_taxi_button(self):
        self.click(MainPageLocators.TransportPickerLocators.CALL_TAXI_BUTTON)

    @allure.step("Выбираем режим 'Оптимальный'")
    def click_optimal_mode(self):
        self.click(MainPageLocators.TransportPickerLocators.OPTIMAL_MODE)

    @allure.step("Выбираем режим 'Быстрый'")
    def click_fast_mode(self):
        self.click(MainPageLocators.TransportPickerLocators.FAST_MODE)

    @allure.step("Выбираем режим 'Свой'")
    def click_custom_mode(self):
        self.click(MainPageLocators.TransportPickerLocators.CUSTOM_MODE)

    @allure.step("Выбираем тип транспорта 'Драйв'")
    def click_drive_type(self):
        self.click(MainPageLocators.TransportPickerLocators.DRIVE_TYPE)
    
    @allure.step("Выбираем тип транспорта")
    def click_transport_type(self, locator):
        self.click(locator)

    @allure.step("Проверяем, что выбранный тип транспорта активен")
    def is_transport_type_active(self, locator):
        element = self.wait_visible(locator)
        return "active" in element.get_attribute("class")
    
    @allure.step("Получаем текст активного режима маршрута")
    def get_active_mode_text(self):
        return self.get_text(MainPageLocators.TransportPickerLocators.ACTIVE_MODE)
    
    @allure.step("Проверяем, что кнопка 'Вызвать такси' активна")
    def is_call_taxi_button_enabled(self):
        return self.is_enabeld_elem(MainPageLocators.TransportPickerLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверяем, что кнопка 'Забронировать' активна")
    def is_book_button_enabled(self):
        return self.is_enabeld_elem(MainPageLocators.TransportPickerLocators.BOOK_BUTTON)

    @allure.step("Проверяем, что маршрут пересчитался")
    def is_route_changed(self, old_text, old_duration):
        return (
            self.is_text_changed(MainPageLocators.TransportPickerLocators.RESULT_TEXT, old_text)
            or
            self.is_text_changed(MainPageLocators.TransportPickerLocators.RESULT_DURATION, old_duration)
        )