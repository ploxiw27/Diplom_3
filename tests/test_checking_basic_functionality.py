import allure

from helpers.urls import *
from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage


class TestCheckingTheBasicFunctionality:

    @allure.title('Проверка перехода на страницу "Конструктор" по клику кнопки «Конструктор»')
    def test_transition_to_the_constructor_page_by_click_button_constructor(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()
        constructor_page = ConstructorPage(driver)
        constructor_page.click_button_constructor_in_header()
        current_url = login_page.check_to_url()

        assert current_url == URL_MAIN_PAGE



    @allure.title('Проверка перехода на страницу "Лента заказов" по клику кнопки «Лента заказов»')
    def test_ransition_to_the_order_feed_page_by_click_button_order_feed(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()

        constructor_page.click_button_feed_of_orders_in_header()
        current_url = constructor_page.check_to_url()


        assert current_url == Urls.FEED_OF_ORDERS_PAGE



    @allure.title('Проверка появление попап окна с деталями ингредиента')
    def test_appearance_of_the_popup_window_with_ingredients_details(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()

        constructor_page.click_button_ingredient_in_constructor()
        ingredient_title = constructor_page.get_name_ingredient_details()


        assert constructor_page.is_displayed_opened_modal_window()

        expected_title = "Флюоресцентная булка R2-D3"
        assert ingredient_title == expected_title

    @allure.title('Проверка закрытия всплывающего окна с помощью клика по «крестику»')
    def test_closing_of_a_popup_window_by_clicking_on_cross(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()

        constructor_page.click_button_ingredient_in_constructor()
        constructor_page.click_button_close_modal_window()

        expected_title = "Соберите бургер"
        actual_title = constructor_page.get_title_assemble_the_burger()

        assert constructor_page.is_displayed_closed_modal_window()
        assert actual_title == expected_title


    @allure.title('Проверка увелечения счетчика ингредиента при добавлении в заказ ингредиента')
    def test_increase_in_the_ingredient_counter_when_adding_an_ingredient_order(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()

        expected_value = constructor_page.get_ingredient_counter_value()
        constructor_page.drag_and_drop_and_verify_r2_d3()

        actual_value = constructor_page.get_ingredient_counter_value()

        assert actual_value > expected_value, (
            f'\nОжидаемое значение (до добавления):\n"{expected_value}"\n'
            f'Фактическое значение (после добавления):\n"{actual_value}"'
        )