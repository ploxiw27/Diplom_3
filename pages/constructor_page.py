import allure

from helpers.urls import *
from locators.base_page_locators import BasePageLocators
from locators.constructor_page_locators import ConstructorPageLocators
from pages.base_page import BasePage


class ConstructorPage(BasePage):

    @allure.step('Открытие страницы "Конструктор"')
    def open_constructor_page(self):
        self.open_page(URL_MAIN_PAGE)

    @allure.step('Клик по кнопке «Конструктор», загрузка страницы "Конструктора"')
    def click_button_constructor_in_header(self):
        self.scroll_and_click(BasePageLocators.CONSTRUCTOR_BUTTON)
        self.wait_for_constructor_page()

    @allure.step('Появления окна ингредиентов')
    def wait_for_ingredient_window(self):
        self.find_element(ConstructorPageLocators.PROPERTIES_MODAL_WINDOW)

    @allure.step('Клик по "Флюоресцентная булка R2-D3" и дождаться появления попап')
    def click_button_ingredient_in_constructor(self):
        self.scroll_and_click(ConstructorPageLocators.INGREDIENT_R2_D3_BUN_LOCATOR)
        self.wait_for_ingredient_window()

    @allure.step('Получение ингредиента в попап: "Флюоресцентная булка R2-D3"')
    def get_name_ingredient_details(self):
        return self.get_text_from_element(ConstructorPageLocators.INGREDIENT_R2_D3_NAME_BUN_MODAL_WINDOW)

    @allure.step('Проверка видимости попап')
    def is_displayed_opened_modal_window(self):
        modal_window = self.wait_for_visible_element(ConstructorPageLocators.PROPERTIES_MODAL_WINDOW)
        return modal_window.is_displayed()

    @allure.step('Проверка открытия попап')
    def is_displayed_closed_modal_window(self):
        return self.find_element(ConstructorPageLocators.CLOSED_CONSTRUCTOR_MODAL_WINDOW).is_displayed()

    @allure.step('Клик по «крестик» для закрытия попап и дождаться закрытия')
    def click_button_close_modal_window(self):
        self.click_to_element_by_script(ConstructorPageLocators.BUTTON_CLOSE_MODAL_WINDOW)
        self.wait_for_constructor_page()

    @allure.step('Проверка видимости "Соберите бургер"')
    def get_title_assemble_the_burger(self):
        return self.get_text_from_element(ConstructorPageLocators.TITLE_ASSEMBLE_THE_BURGER)

    @allure.step('Получение значение счётчика ингредиента')
    def get_ingredient_counter_value(self):
        return self.get_text_from_element(ConstructorPageLocators.INGREDIENT_COUNTER)

    @allure.step('Перетащить булку "Флюоресцентная булка R2-D3" в корзину и проверить её видимость в корзине')
    def drag_and_drop_and_verify_r2_d3(self):
        self.drag_and_drop_element(ConstructorPageLocators.INGREDIENT_R2_D3_BUN_LOCATOR,
                                   ConstructorPageLocators.BURGER_CONSTRUCTOR_BASKET)
        return self.get_text_from_element(ConstructorPageLocators.INGREDIENT_R2_D3_BUN_IN_BASKET_CONSTRUCTOR)

    @allure.step('Клик по «Оформить заказ» на странице "Конструктор" и дождаться появления номера заказа в открывшемся попап')
    def click_create_order_button(self):
        self.click_to_element_by_script(ConstructorPageLocators.BUTTON_PLACE_ORDER)
        self.wait_for_real_order_number(ConstructorPageLocators.NUMBER_ORDER_MODAL_WINDOW)

    @allure.step('Получение номера заказа из попап')
    def get_number_of_order(self):
        identifier = self.get_element(ConstructorPageLocators.NUMBER_ORDER_MODAL_WINDOW).text
        return identifier