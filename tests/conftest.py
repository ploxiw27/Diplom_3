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

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to use for testing")
# Фикстура запускает браузеры Chrome, Firefox и закрывает их завершению теста
@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    driver = None
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.set_window_size(1920, 1080)
    driver.get(URL_MAIN_PAGE)

    yield driver
    driver.quit()  # Закрыть браузер после завершения теста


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