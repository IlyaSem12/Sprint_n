import allure
import pytest
from conftest import *
from config import FROM_INPUT_DATA, TO_INPUT_DATA


@allure.epic("Главная страница")
@allure.tag('main page')
@pytest.mark.gui
class TestYaMapsForm:
    
    @allure.feature("Route drawing")
    @allure.title(f'Проверка отрисовки маршрута"')
    def test_yamaps_form_success_fill_destinations_inputs_view_route_points(self,main_page):
        '''Тест проверяет при вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" на карте отображаются две точки начала и конца маршрута'''
        page = main_page
        page.dst_inputs.fill_from_input(FROM_INPUT_DATA)
        page.dst_inputs.fill_input_to(TO_INPUT_DATA)
        with allure.step("Проверяем появление маршрута"):
            assert  page.yamaps_form.is_visible_point_a(), f'Точка А не появилась'
            assert  page.yamaps_form.is_visible_point_b(), f'Точка B не появилась'