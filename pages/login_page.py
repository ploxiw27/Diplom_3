import allure

from helpers.urls import *
from locators.personal_account_page_locators import *
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Открытие страницы авторизации')
    def open_login_page(self):
        self.open_page(Urls.LOGIN_PAGE)

    @allure.step('Заполнение поля "Email"')
    def fill_email_field(self, email):
        self.click_to_element_by_script(PersonalAccountPageLocators.FIELD_EMAIL)
        self.set_text_in_element(locator=PersonalAccountPageLocators.FIELD_EMAIL, text=email)

    @allure.step('Заполнение поля "Пароль"')
    def fill_password_field(self, password):
        self.click_to_element_by_script(PersonalAccountPageLocators.FIELD_PASSWORD)
        self.set_text_in_element(locator=PersonalAccountPageLocators.FIELD_PASSWORD, text=password)

    @allure.step('Клик по кнопке "Войти"')
    def click_login_button(self):
        self.click_to_element_by_script(PersonalAccountPageLocators.THE_LOGIN_BUTTON)

    @allure.step('Заполнение поля "Email", "Пароль" и клик по кнопке "Войти"')
    def fill_authorize_form_and_click_enter(self, email, password):
        self.fill_email_field(email)
        self.fill_password_field(password)
        self.click_login_button()
        self.wait_for_constructor_page()