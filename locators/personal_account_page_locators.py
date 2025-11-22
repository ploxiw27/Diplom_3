from selenium.webdriver.common.by import By

class PersonalAccountPageLocators:

    # Элементы входа в аккаунт:
    # Вход
    LOGIN = (By.XPATH, '//h2[text()="Вход"]')

    # Email
    FIELD_EMAIL = (By.XPATH, '//label[text()="Email"]/following-sibling::input')

    # Пароль
    FIELD_PASSWORD = (By.XPATH, '//input[@name = "Пароль"]')

    # кнопка "Войти"
    THE_LOGIN_BUTTON  = (By.XPATH, '//button[text()="Войти"]')

    # ссылка "Зарегистрироваться"
    LOGIN_REGISTER_BUTTON = (By.XPATH, '//a[text() = "Зарегистрироваться"]')

    # Ошибка: пароль не прошел валидацию
    ERROR_INCORRECT_PASSWORD = (By.XPATH, '//p[text() = "Некорректный пароль"]')

    # кнопка "Зарегистрироваться"
    THE_REGISTER_BUTTON = (By.XPATH, '//button[text() = "Зарегистрироваться"]')

    # кнопка "Выход"
    EXIT_ACCOUNT_PAGE_BUTTON = (By.XPATH, ".//button[text()='Выход']")

    # "Имя"
    FIELD_NAME = (By.XPATH, '//label[text()="Имя"]/following-sibling::input')