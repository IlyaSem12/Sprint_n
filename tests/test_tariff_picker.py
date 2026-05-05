import allure
import pytest
from conftest import *
from locators.main_page_locators import MainPageLocators


@allure.epic("Главная страница")
@allure.tag('main page')
@pytest.mark.gui
class TestTariffPicker:
    
    @allure.feature("Tariff Picker Form")
    @allure.title("Проверка открытия формы заказа такси")
    def test_tariff_picker_is_opened_tariff_form(self, main_page, choose_fast_in_transport_picker):
        '''Тест проверяет открытие формы заказа такси со всеми 6 тарифами по ТЗ, один из них активный'''
        page = main_page
        with allure.step("Проверяем, что форма заказа такси открылась"):
            assert page.tariff_picker.is_opened(), "Форма заказа такси не открылась"
        with allure.step("Проверяем, что отображаются 6 тарифов"):
            assert page.tariff_picker.get_tariffs_count() == 6, "Количество тарифов не равно 6"
        with allure.step("Проверяем, что один из тарифов активен"):
            assert page.tariff_picker.is_active_tariff_visible(), "Активный тариф не отображается"

    @allure.feature("Tariff Picker Form")
    @pytest.mark.parametrize(
    "tariff_name, tariff_locator",
        [
            pytest.param("Рабочий", MainPageLocators.TariffPickerLocators.WORK_TARIFF, id="work"),
            pytest.param("Сонный", MainPageLocators.TariffPickerLocators.SLEEPY_TARIFF, id="sleepy"),
            pytest.param("Отпускной", MainPageLocators.TariffPickerLocators.VACATION_TARIFF, id="vacation"),
            pytest.param("Разговорчивый", MainPageLocators.TariffPickerLocators.TALKATIVE_TARIFF, id="talkative"),
            pytest.param("Утешительный", MainPageLocators.TariffPickerLocators.COMFORT_TARIFF, id="comfort"),
            pytest.param("Глянцевый", MainPageLocators.TariffPickerLocators.GLOSSY_TARIFF, id="glossy"),
        ]
    )
    def test_tariff_picker_tariffs_visible(self, main_page, choose_fast_in_transport_picker, tariff_name, tariff_locator):
        '''Тест проверяет отображение тарифов: Рабочий, Сонный, Отпускной, Разговорчивый, Утешительный, Глянцевый'''
        allure.dynamic.title(f"Проверка отображения тарифа {tariff_name}")
        page = main_page
        with allure.step(f"Проверяем наличие тарифа '{tariff_name}'"):
            assert page.tariff_picker.is_tariff_visible(tariff_locator), f"Тариф '{tariff_name}' не отображается"
    
    @allure.feature("Tariff Picker Form")
    @pytest.mark.parametrize(
    "tariff_name, expected_description",
        [
            pytest.param("Рабочий", TEXT_WORK_TARIFF, id="work_description"),
            pytest.param("Сонный", TEXT_SLEEPY_TARIFF,marks=pytest.mark.xfail(reason="Баг: описание тарифа 'Сонный' не соответствует ТЗ"), id="sleepy_description"),
            pytest.param("Отпускной", TEXT_VACATION_TARIFF, id="vacation_description"),
            pytest.param("Разговорчивый",TEXT_TALKATIVE_TARIFF, marks=pytest.mark.xfail(reason="Баг: описание тарифа 'Разговорчивый' не соответствует ТЗ"), id="talkative_description"),
            pytest.param("Утешительный", TEXT_COMFORT_TARIFF, id="comfort_description"),
            pytest.param("Глянцевый", TEXT_GLOSSY_TARIFF, id="glossy_description"),
        ]
    )
    def test_tariff_picker_tooltip_description(self, main_page, choose_fast_in_transport_picker, tariff_name, expected_description):
        '''Тест проверяет При наведении на иконку i в правом верхнем углу каждого тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ'''
        allure.dynamic.title(f"Проверка описания тарифа {tariff_name}")
        page = main_page
        page.tariff_picker.click_tariff_by_name(tariff_name)
        with allure.step(f"Наводим курсор на иконку i тарифа '{tariff_name}'"):
            page.tariff_picker.hover_tariff_info(tariff_name)
        with allure.step(f"Проверяем описание тарифа '{tariff_name}'"):
            actual_description = page.tariff_picker.get_tariff_tooltip_description(tariff_name)
            assert actual_description == expected_description, f"Описание тарифа '{tariff_name}' не соответствует ТЗ"

    @allure.feature("Tariff Picker Form")
    @pytest.mark.parametrize(
    "field_name, check_method",
        [
            pytest.param("Телефон", "is_phone_field_visible", id="phone_field"),
            pytest.param("Способ оплаты", "is_payment_field_visible", id="payment_field"),
            pytest.param("Комментарий водителю", "is_comment_field_visible", id="comment_field"),
            pytest.param("Требования к заказу", "is_requirements_block_visible", id="requirements_block"),
            pytest.param("Кнопка 'Ввести номер и заказать'", "is_order_button_visible", id="order_button"),
        ]
    )
    def test_tariff_picker_form_fields_visible(self, main_page, choose_fast_in_transport_picker, field_name, check_method):
        '''Тест проверяет под тарифами отображается блок с полями Телефон, Способ оплаты, Комментарий водителю, Требования к заказу Заказ тарифа Такси.'''
        allure.dynamic.title(f"Проверка блока {field_name} формы заказа такси")
        page = main_page
        with allure.step(f"Проверяем: {field_name}"):
            method = getattr(page.tariff_picker, check_method)
            assert method(), f"{field_name} не отображается"
