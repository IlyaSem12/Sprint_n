import pytest
import allure
from config import *
from selenium import webdriver 
from pages.main_page import MainPage
from locators.main_page_locators import *
from locators.common_locators import *


@pytest.fixture
def browser():
    '''Фикструа для получения инстанса драйвера'''
    with allure.step("Окрываем браузер"):
        driver = webdriver.Chrome()
        driver.maximize_window()
    yield driver
    with allure.step("Закрываем браузер"):
        driver.quit()

@pytest.fixture
def main_page(browser):
    """Фикстура для перехода на главную страницу"""
    with allure.step(f"Преходим на главную страницу '{BASE_URL}'"):
        page = MainPage(browser)#Создаем объект класса MainPageScooter
        page.open(BASE_URL) #переходим по ссылке
        #добавляем явное ожиданяие для прогрузки страницы
        page.wait_for_load_main_page()
    return page

@pytest.fixture
def fill_dst_input(main_page):
    """Фикстура поедварительно заполняет поля "Откуда" и "Куда"""
    dst = main_page.dst_inputs
    dst.fill_from_input(FROM_INPUT_DATA)
    dst.fill_input_to(TO_INPUT_DATA)

@pytest.fixture
def choose_fast_in_transport_picker(main_page, fill_dst_input):
    """Фикстура поедварительно выбирает вид маршрута 'быстрый'"""
    with allure.step(f"Выбираем вид маршрута 'быстрый' и нажимаем кнопку Вызвать такси"):
        picker = main_page.transport_picker
        picker.wait_load_transport_picker()
        picker.click_fast_mode()
        picker.click_call_taxi_button()

@pytest.fixture
def prepare_taxi_order(main_page,  choose_fast_in_transport_picker):
    """Фикстура предварительного для заказа такси"""
    main_page.tariff_picker.click_work_tariff()
    tariff_price = main_page.tariff_picker.get_work_tariff_price().replace(" ", "")
    main_page.tariff_picker.enable_laptop_table_checkbox()
    main_page.tariff_picker.click_order_button()
    return tariff_price

@pytest.fixture
def taxi_order_search_window(main_page, prepare_taxi_order):
    """Фикстура для закрытия заказа такси после теста"""
    page = main_page
    tariff_price = prepare_taxi_order
    yield tariff_price
    if page.taxi_order_status.is_order_window_visible():
        page.taxi_order_status.click_cancel_button()