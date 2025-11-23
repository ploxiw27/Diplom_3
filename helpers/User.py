import allure
import requests

from helpers.urls import Endpoints


class User:

    # Регистрация нового пользователя
    @staticmethod
    @allure.step('Регистрация пользователя')
    def register_user(user):
        response = requests.post(url=Endpoints.CREATE_USER, json=user)
        return response