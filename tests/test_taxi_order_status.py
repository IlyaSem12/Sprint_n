import allure
import pytest
from conftest import *


@allure.epic("Главная страница")
@allure.tag('main page')
@pytest.mark.gui
class TestTaxiOrderStatus:
    
    @allure.feature("Taxi Order")
    @pytest.mark.parametrize(
        "element_name, check_method",
        [
            pytest.param("Окно ожидания машины", "is_order_window_visible", id="search_window"),
            pytest.param("Заголовок 'Поиск машины'", "is_search_title_visible", id="search_title"),
            pytest.param("Таймер обратного отсчета", "is_timer_visible", id="timer"),
            pytest.param("Кнопка Отменить", "is_cancel_button_visible", id="cancel_button"),
            pytest.param("Кнопка Детали", "is_details_button_visible", id="details_button"),
        ]
    )
    def test_taxi_search_window_success_get_elements(self,main_page, taxi_order_search_window, element_name, check_method):
        '''Тест проверяет элементы окна ожидания машины такси: Поиск машины, Таймер обратного отсчета,Кнопки Отменить и Детали '''
        allure.dynamic.title(f"Проверка элементов окна ожидания машины такси: {element_name}")
        page = main_page
        with allure.step(f"Проверяем элемент: {element_name}"):
            method = getattr(page.taxi_order_status, check_method)
            assert method(), f"{element_name} не отображается"
    
    @allure.feature("Taxi Order")
    @pytest.mark.parametrize(
    "field_name, get_method, expected_value",
        [
            pytest.param("Адрес подачи", "get_from_address", FROM_INPUT_DATA, id="from_address"),
            pytest.param("Адрес назначения", "get_to_address", TO_INPUT_DATA, id="to_address"),
            pytest.param("Способ оплаты", "get_payment_method", "Наличные", id="payment_method"),
            pytest.param("Заголовок Еще про поездку", "get_trip_info_title", "Еще про поездку", id="trip_info_title"),
        ]
    )
    def test_taxi_order_details_success_get_data( self,main_page, taxi_order_search_window, field_name, get_method, expected_value):
        '''Тест проверяет данные в деталях заказа такси: Адрес подачи, Адрес назначения,Способ оплаты, Заголовок Еще про поездку '''
        allure.dynamic.title(f"Проверка данных в деталях заказа такси: {field_name}")
        page = main_page
        with allure.step("Открываем детали заказа"):
            page.taxi_order_status.click_details_button()
        with allure.step("Проверяем, что блок Детали отображается"):
            assert page.taxi_order_status.is_order_details_visible(), "Блок Детали не отображается"
        with allure.step(f"Проверяем поле: {field_name}"):
            actual_value = getattr(page.taxi_order_status, get_method)()
            assert expected_value in actual_value, f"{field_name}: ожидали '{expected_value}', получили '{actual_value}'"
    
    @allure.feature("Taxi Order")
    @allure.title("Проверка стоимости в деталях заказа такси")
    def test_taxi_order_details_success_get_price(self, main_page,taxi_order_search_window):
        '''Тест проверяет стоимость в деталях заказа такси'''
        page = main_page
        tariff_price = taxi_order_search_window
        page.taxi_order_status.click_details_button()
        details_price = (
            page.taxi_order_status.get_trip_price()
            .replace("Стоимость", "")
            .replace("-", "")
            .replace(" ", "")
        )
        assert details_price == tariff_price, f"Стоимость в деталях '{details_price}' не равна стоимости тарифа '{tariff_price}'"

    @allure.feature("Taxi Order")
    @pytest.mark.parametrize(
    "element_name, check_method",
        [
            pytest.param("Окно заказа", "is_order_window_visible", id="order_window"),
            pytest.param("Номер автомобиля", "is_car_number_visible", id="car_number"),
            pytest.param("Картинка тарифа", "is_car_tariff_image_visible", id="tariff_image"),
            pytest.param("Фото водителя", "is_driver_photo_visible", id="driver_photo"),
            pytest.param("Рейтинг водителя", "is_driver_rating_visible", id="driver_rating"),
            pytest.param("Имя водителя", "is_driver_name_visible", id="driver_name"),
            pytest.param("Кнопка Отменить", "is_cancel_button_visible", id="cancel_button"),
            pytest.param("Кнопка Детали", "is_details_button_visible", id="details_button"),
        ]
    )
    def test_taxi_order_success_get_elements_in_completed_order_window( self, main_page, taxi_order_search_window, element_name, check_method ):
        '''Тест проверяет элементы окна совершенного заказа такси'''
        allure.dynamic.title(f"Проверка элементов окна совершенного заказа такси: {element_name}")
        page = main_page
        with allure.step("Ожидаем окончания таймера поиска машины"):
            page.taxi_order_status.wait_order_completed()
        with allure.step(f"Проверяем элемент: {element_name}"):
            method = getattr(page.taxi_order_status, check_method)
            assert method(), f"{element_name} не отображается"
    
    @allure.feature("Taxi Order")
    @allure.title("Проверка отмены заказа такси")
    def test_taxi_order_cancel_click_button_cancel_order_window_closed(self, main_page, prepare_taxi_order):
        '''Тест проверяет кнопку отмены заказа такси'''
        page = main_page
        with allure.step("Нажимаем кнопку Отменить"):
            page.taxi_order_status.click_cancel_button()
        with allure.step("Проверяем, что окно заказа закрылось"):
            assert page.taxi_order_status.is_order_window_closed(), "Окно заказа не закрылось"