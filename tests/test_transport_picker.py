import allure
import pytest
from conftest import *
from config import FROM_INPUT_DATA, TO_INPUT_DATA
from locators.main_page_locators import MainPageLocators


@allure.epic("Главная страница")
@allure.tag('main page')
@pytest.mark.gui
class TestTransportPicker:
    
    @allure.feature("Transport Picker")
    @allure.title(f'Проверка отрисовки блока с выбором маршрута"')
    def test_transport_picker_form_fill_destinations_inputs_view_transport_picker_form(self,main_page):
        '''Тест проверяет при вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута'''
        page = main_page
        dst = page.dst_inputs
        transport_pick = page.transport_picker
        dst.fill_from_input(FROM_INPUT_DATA)
        dst.fill_input_to(TO_INPUT_DATA)
        with allure.step("Проверяем появление блока маршрута"):
            assert transport_pick.is_visible_transport_picker(), "Блока маршрута не появился"
    
    @allure.feature("Transport Picker")
    @allure.title(f'Проверка отрисовки блока с выбором маршрута с текстом "Авто Бесплатно В пути 0 мин."')
    def test_transport_picker_fill_destinations_inputs_same_addresses_view_transport_picker_form(self, main_page):
        '''Тест проверяет при вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута с текстом "Авто Бесплатно В пути 0 мин."'''
        page = main_page
        dst = page.dst_inputs
        transport_pick = page.transport_picker
        dst.fill_from_input(FROM_INPUT_DATA)
        dst.fill_input_to(FROM_INPUT_DATA)
        transport_pick.wait_load_transport_picker()
        with allure.step("Проверяем текст для одинаковых адресов"):
            text = transport_pick.get_result_text()
            duration = transport_pick.get_duration_text()
            assert TRANSPORT_PICKER_RESULT_TEXT == text , f"Текст стоимости маргрута не совпадает.\nОжидали:{TRANSPORT_PICKER_RESULT_TEXT};\nПолучили:{text}"
            assert TRANSPORT_PICKER_DURATION_TEXT == duration, f"Текст длительность маршрута не совпадает.\nОжидали:{TRANSPORT_PICKER_DURATION_TEXT};\nПолучили:{duration}"
    
    @allure.feature("Transport Picker")
    @allure.title("Проверка переключения между Оптимальный и Быстрый")
    def test_transport_picker_switch_optimal_fast_route_modes(self, main_page, fill_dst_input):
        '''Тест проверяет при переключении между видами маршрута (Оптимальный\Быстрый) происходит смена активного таба и пересчет времени и стоимости маршрута'''
        page = main_page
        transport_pick = page.transport_picker
        transport_pick.wait_load_transport_picker()
        with allure.step("Переключаемся на Оптимальный"):
            transport_pick.click_optimal_mode()
            assert transport_pick.get_active_mode_text() == TYPE_OPTIMUM, "Переключение на вид маршрута 'Оптимальный' не произошло"
        old_text = transport_pick.get_result_text()
        old_duration = transport_pick.get_duration_text()
        with allure.step("Переключаемся на режим Быстрый"):
            transport_pick.click_fast_mode()
            assert transport_pick.get_active_mode_text() == TYPE_FAST, "Переключение на вид маршрута 'Быстрый' не произошло"
        assert transport_pick.is_route_changed(old_text, old_duration), "Маршрут не пересчитался"

    @allure.feature("Transport Picker")
    @pytest.mark.parametrize("transport_name, transport_locator",
        [
            pytest.param("Машина", MainPageLocators.TransportPickerLocators.CAR_TYPE, id = "active_car"),
            pytest.param("Пешком", MainPageLocators.TransportPickerLocators.WALK_TYPE, id = "active_walk"),
            pytest.param("Такси", MainPageLocators.TransportPickerLocators.TAXI_TYPE, id = "active_taxi"),
            pytest.param("Велосипед", MainPageLocators.TransportPickerLocators.BIKE_TYPE, id = "active_bike"),
            pytest.param("Самокат", MainPageLocators.TransportPickerLocators.SCOOTER_TYPE, id = "active_scooter"),
            pytest.param("Драйв", MainPageLocators.TransportPickerLocators.DRIVE_TYPE, id = "active_drive"),
        ]
    )
    def test_transport_picker_custom_mode_transport_types_are_active( self, main_page,fill_dst_input, transport_name, transport_locator):
        '''Тест проверяет при переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения: Машина, Пешком, Такси, Велосипед, Самокат, Драйв'''
        allure.dynamic.title(f"Проверка активности типа транспорта {transport_name} в режиме Свой")
        page = main_page
        transport_pick = page.transport_picker
        transport_pick.wait_load_transport_picker()
        with allure.step("Переключаемся на режим Свой"):
            transport_pick.click_custom_mode()
        with allure.step("Проверяем, что активен таб Свой"):
            assert transport_pick.get_active_mode_text() == TYPE_OWN, "Переключение на вид маршрута 'Свой' не произошло"
        with allure.step(f"Выбираем тип транспорта: {transport_name}"):
            transport_pick.click_transport_type(transport_locator)
        with allure.step(f"Проверяем, что тип транспорта '{transport_name}' стал активным"):
            assert transport_pick.is_transport_type_active(transport_locator), f"Тип транспорта '{transport_name}' не стал активным"
    
    @allure.feature("Transport Picker")
    @allure.title("Проверка кнопки 'Вызвать такси' в режиме 'Быстрый'")
    def test_transport_picker_fast_mode_call_taxi_button_enabled(self, main_page, fill_dst_input):
        '''Тест проверяет при выборе вида маршрута Быстрый активна кнопка Вызвать такси'''
        page = main_page
        transport_pick = page.transport_picker
        transport_pick.wait_load_transport_picker()
        with allure.step("Выбираем режим Быстрый"):
            transport_pick.click_fast_mode()
        with allure.step("Проверяем, что кнопка Вызвать такси активна"):
            assert transport_pick.is_call_taxi_button_enabled(), "Кнопка Вызвать такси не активна"

    @allure.feature("Transport Picker")
    @allure.title("Проверка кнопки Забронировать для режима Свой и типа Драйв")
    def test_transport_picker_custom_mode_drive_book_button_enabled(self, main_page, fill_dst_input):
        '''Тест проверяет при выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать'''
        page = main_page
        transport_pick = page.transport_picker
        transport_pick.wait_load_transport_picker()
        with allure.step("Выбираем режим Свой"):
            transport_pick.click_custom_mode()
        with allure.step("Выбираем тип транспорта Драйв"):
            transport_pick.click_drive_type()
        with allure.step("Проверяем, что кнопка Забронировать активна"):
            assert transport_pick.is_book_button_enabled(), "Кнопка Забронировать не активна"