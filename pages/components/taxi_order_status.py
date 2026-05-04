import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class TaxiOrderStatus(BasePage):

    allure.step("ожидаем, что отображается окно заказа такси")
    def is_order_window_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.ORDER_HEADER)

    allure.step("Проверяем, что отображается окно заказа такси")
    def is_order_window_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.ORDER_HEADER)

    @allure.step("Проверяем наличие заголовка заказа")
    def is_order_title_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.ORDER_TITLE)

    @allure.step("Проверяем наличие номера автомобиля")
    def is_car_number_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.ORDER_NUMBER, timeout=60)

    @allure.step("Проверяем наличие имени водителя")
    def is_driver_name_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.DRIVER_NAME)

    @allure.step("Проверяем наличие рейтинга водителя")
    def is_driver_rating_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.DRIVER_RATING, timeout=60)

    @allure.step("Проверяем заголовок поиска машины")
    def is_search_title_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.SEARCH_TITLE)
    
    @allure.step("Проверяем наличие кнопки Детали")
    def is_details_button_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.DETAILS_BUTTON)

    @allure.step("Проверяем наличие кнопки Отменить")
    def is_cancel_button_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.CANCEL_BUTTON)

    @allure.step("Проверяем наличие таймера")
    def is_timer_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.TIMER)

    @allure.step("Проверяем наличие кнопки 'Отменить'")
    def is_cancel_button_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.CANCEL_BUTTON, timeout=60)

    @allure.step("Проверяем наличие кнопки 'Детали'")
    def is_details_button_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.DETAILS_BUTTON, timeout=60)

    @allure.step("Проверяем наличие картинки тарифа")
    def is_car_tariff_image_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.CAR_TARIFF_IMAGE, timeout=60)

    @allure.step("Проверяем наличие фото водителя")
    def is_driver_photo_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.DRIVER_PHOTO)

    @allure.step("Нажимаем кнопку 'Детали'")
    def click_details_button(self):
        self.click(MainPageLocators.TaxiOrderStatusLocators.DETAILS_BUTTON)

    @allure.step("Проверяем наличие блока деталей заказа")
    def is_order_details_visible(self):
        return self.is_visible(MainPageLocators.TaxiOrderStatusLocators.ORDER_DETAILS)

    @allure.step("Ожидаем завершение поиска машины")
    def wait_order_completed(self):
        self.wait_visible(MainPageLocators.TaxiOrderStatusLocators.CAR_NUMBER, timeout=60)

    @allure.step("Получаем заголовок блока Еще про поездку")
    def get_trip_info_title(self):
        return self.get_text(MainPageLocators.TaxiOrderStatusLocators.TRIP_INFO_TITLE)

    @allure.step("Получаем адрес подачи")
    def get_from_address(self):
        return self.get_text(MainPageLocators.TaxiOrderStatusLocators.FROM_ADDRESS)

    @allure.step("Получаем адрес назначения")
    def get_to_address(self):
        return self.get_text(MainPageLocators.TaxiOrderStatusLocators.TO_ADDRESS)

    @allure.step("Получаем способ оплаты")
    def get_payment_method(self):
        return self.get_text(MainPageLocators.TaxiOrderStatusLocators.PAYMENT_METHOD)

    @allure.step("Получаем стоимость поездки из деталей")
    def get_trip_price(self):
        return self.get_text(MainPageLocators.TaxiOrderStatusLocators.TRIP_PRICE)

    @allure.step("Нажимаем кнопку 'Отменить'")
    def click_cancel_button(self):
        self.click(MainPageLocators.TaxiOrderStatusLocators.CANCEL_BUTTON)

    @allure.step("Проверяем, что окно заказа закрылось")
    def is_order_window_closed(self):
        return self.wait_invisible(MainPageLocators.TaxiOrderStatusLocators.ORDER_HEADER, timeout=20)