from selenium.webdriver.common.by import By


class BasePageLocators:
    # Logo
    LOGO = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")

    # Конструктор
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(), 'Конструктор')]")

    # Лента Заказов
    ORDER_FEED_BUTTON = (By.XPATH, "//p[contains(text(), 'Лента Заказов')]")

    # Личный кабинет
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")

    # Вход в аккаунт
    LOGIN_IN_MAIN_BUTTON = (By.XPATH, './/button[text() = "Войти в аккаунт"]')