import os
import sys

# Добавляем путь к корневой директории, где находится helpers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

import copy

import pytest
from selenium import webdriver

from helpers.Generators import *
from helpers.User import *
from helpers.urls import *
from helpers.urls import Endpoints


# Фикстура запускает браузеры Chrome, Firefox и закрывает их завершению теста
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    global driver
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
        driver.get(URL_MAIN_PAGE)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
        driver.get(URL_MAIN_PAGE)
    yield driver
    driver.quit()

# Фикстура генерации данных пользователя
@pytest.fixture(scope='function')
def random_user():
    payload = Generators.generate_payload()
    email = payload["email"]
    password = payload["password"]

    response = User.register_user(payload)
    access_token = response.json().get("access_token")
    yield email, password
    with allure.step("Удаление пользователя через API"):
        login_payload = copy.deepcopy(payload)
        del login_payload["name"]
        response_login = requests.post(url=Endpoints.LOGIN_USER, json=login_payload)
        if response_login.status_code == 200:
            header = {'Authorization': access_token}
            requests.delete(Endpoints.DELETE_USER, headers=header)