import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class TariffPicker(BasePage):

    @allure.step("Проверяем, что форма заказа такси открылась")
    def is_opened(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.FORM)

    @allure.step("Получаем количество тарифов такси")
    def get_tariffs_count(self):
        return len(self.find(MainPageLocators.TariffPickerLocators.TARIFF_CARDS))

    @allure.step("Проверяем, что есть активный тариф")
    def is_active_tariff_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.ACTIVE_TARIFF)

    @allure.step("Проверяем наличие тарифа")
    def is_tariff_visible(self, locator):
        return self.is_visible(locator)

    @allure.step("Наводим курсор на иконку информации тарифа")
    def hover_tariff_info(self, tariff_name):
        locator = (
            MainPageLocators.TariffPickerLocators.TARIFF_INFO_BUTTON_BY_NAME[0],
            MainPageLocators.TariffPickerLocators.TARIFF_INFO_BUTTON_BY_NAME[1].format(tariff_name)
        )
        self.hover(locator)

    @allure.step("Получаем описание тарифа из tooltip")
    def get_tariff_tooltip_description(self, tariff_name):
        locator = (
            MainPageLocators.TariffPickerLocators.TARIFF_TOOLTIP_DESCRIPTION_BY_NAME[0],
            MainPageLocators.TariffPickerLocators.TARIFF_TOOLTIP_DESCRIPTION_BY_NAME[1].format(tariff_name)
        )
        return self.get_text(locator)

    @allure.step("Выбираем тариф")
    def click_tariff_by_name(self, tariff_name):
        locator = (
            MainPageLocators.TariffPickerLocators.TARIFF_BY_NAME[0],
            MainPageLocators.TariffPickerLocators.TARIFF_BY_NAME[1].format(tariff_name)
        )
        self.click(locator)

    
    @allure.step("Проверяем наличие поля Телефон")
    def is_phone_field_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.PHONE_FIELD)

    @allure.step("Проверяем наличие поля Способ оплаты")
    def is_payment_field_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.PAYMENT_FIELD)

    @allure.step("Проверяем наличие поля Комментарий водителю")
    def is_comment_field_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.COMMENT_INPUT)

    @allure.step("Проверяем наличие блока Требования к заказу")
    def is_requirements_block_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.REQUIREMENTS_BLOCK)

    @allure.step("Проверяем наличие кнопки Ввести номер и заказать")
    def is_order_button_visible(self):
        return self.is_visible(MainPageLocators.TariffPickerLocators.ORDER_BUTTON)
    
    @allure.step("Выбираем тариф 'Рабочий'")
    def click_work_tariff(self):
        self.click(MainPageLocators.TariffPickerLocators.WORK_TARIFF)

    @allure.step("Получаем стоимость тарифа 'Рабочий'")
    def get_work_tariff_price(self):
        return self.get_text(MainPageLocators.TariffPickerLocators.WORK_TARIFF_PRICE)

    @allure.step("Раскрываем блок 'Требования к заказу'")
    def expand_requirements(self):
        self.click(MainPageLocators.TariffPickerLocators.REQS_HEADER)
        self.wait_visible(MainPageLocators.TariffPickerLocators.REQS_BODY)

    @allure.step("Включаем чекбокс 'Столик для ноутбука'")
    def enable_laptop_table_checkbox(self):
        self.expand_requirements()
        checkbox = self.find(MainPageLocators.TariffPickerLocators.LAPTOP_TABLE_CHECKBOX)[0]
        if not checkbox.is_selected():
            self.click(MainPageLocators.TariffPickerLocators.LAPTOP_TABLE_SWITCH)

    @allure.step("Нажимаем кнопку 'Ввести номер и заказать'")
    def click_order_button(self):
        self.click(MainPageLocators.TariffPickerLocators.ORDER_BUTTON)